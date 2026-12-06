"""Read-only catalogue identity/date checks, owned exclusively by discovery worker."""
import datetime
import re
import time
import unicodedata
import urllib.request

from naim_native_probe import NoRedirect
from tidal_catalog import TidalCatalog, CatalogError


def normalized(value):
    text = unicodedata.normalize('NFKD', value).casefold()
    return ''.join(c for c in text if c.isalnum() and not unicodedata.combining(c))


def base_title(value):
    # Edition suffixes may share a work identity. Live/acoustic/instrumental
    # versions are intentionally NOT collapsed into the original recording.
    suffix = re.search(r'\s*[\[(]([^\])]+)[\])]\s*$', value)
    if suffix and not re.search(r'\b(?:live|acoustic|instrumental|remix\w*|re[- ]?record\w*)\b', suffix[1], re.I):
        if re.search(r'remaster|deluxe|legacy|anniversary|expanded|special edition', suffix[1], re.I):
            value = value[:suffix.start()]
    return value.strip()


def explicit_years(prompt, context=''):
    """Only unambiguous numeric user-era syntax; do not derive dates from model claims."""
    if re.search(r'\b(?:any|all) (?:era|decade|year)s?\b', prompt, re.I):
        return None
    inherited = context.partition('\nKeep these preferences: ')[2]
    for text in (prompt, inherited):
        if re.search(r'\b(?:not|except|before|after|earlier|later)\b.*\b(?:18|19|20)\d{2}', text, re.I):
            return 'ambiguous'
        ranges = [(int(a), int(b)) for a, b in re.findall(r'\b((?:18|19|20)\d{2})\s*(?:-|–|to|through)\s*((?:18|19|20)\d{2})\b', text)]
        ranges += [(int(y), int(y)+9) for y in re.findall(r'\b((?:18|19|20)\d0)[’\x27]?s\b', text, re.I)]
        if not ranges:
            ranges = [(int(y), int(y)) for y in re.findall(r'\b(?:from|in|released in)\s+((?:18|19|20)\d{2})\b', text, re.I)]
        if ranges:
            valid = {(a, b) for a, b in ranges if a <= b}
            # Multiple distinct ranges need clarification, not an invented union.
            return next(iter(valid)) if len(valid) == 1 else 'ambiguous'
    return None


def clipped_text(text, maximum):
    raw = text.encode('utf-8')
    return text if len(raw) <= maximum else raw[:maximum-3].decode('utf-8', errors='ignore') + '...'


def intent_summary(prompt, context):
    """Carry the user's intent, not provider assertions about rejected recordings."""
    prior = context.partition('\nKeep these preferences: ')[0].strip()
    if not prior:
        return clipped_text(prompt, 1000)
    latest = '\nRefinement: ' + clipped_text(prompt, 600)
    return clipped_text(prior, 1000 - len(latest.encode('utf-8'))) + latest


def retained_constraints(values, years, prompt):
    if years is None and not re.search(r'\b(?:any|all) (?:era|decade|year)s?\b', prompt, re.I):
        return values
    kept = []
    for value in values:
        if explicit_years(value) is not None:
            value = re.sub(r'\b(?:18|19|20)\d{2}(?:[’\x27]?s)?(?:\s*(?:-|–|to|through)\s*(?:18|19|20)\d{2})?\b', '', value)
            value = re.sub(r'\b(?:from|in|the|between)\s*$', '', value).strip(' ,;:-')
        if value and value not in kept: kept.append(value)
    exact = [str(years[0]) + '-' + str(years[1])] if years else []
    return (exact + kept)[:8]


class BudgetOpener:
    def __init__(self, opener=None, clock=time.monotonic):
        self.opener = opener or urllib.request.build_opener(NoRedirect())
        self.clock, self.deadline = clock, 0

    def open(self, request, timeout):
        remaining = self.deadline - self.clock()
        if remaining <= 0:
            raise TimeoutError('Catalogue verification budget exhausted')
        return self.opener.open(request, timeout=min(timeout, 3, remaining))


def candidates(page, kind):
    included = {(x.get('type'), x.get('id')): x for x in page.get('included', []) if isinstance(x, dict)}
    for ref in page.get('data', []):
        if not isinstance(ref, dict) or ref.get('type') != kind:
            continue
        resource = included.get((kind, ref.get('id')), ref)
        attrs = resource.get('attributes') or {}
        title = attrs.get('name') if kind == 'artists' else attrs.get('title')
        if not isinstance(title, str) or not title.strip():
            continue
        credits = []
        for artist in (resource.get('relationships', {}).get('artists') or {}).get('data', []):
            name = (included.get(('artists', artist.get('id')), {}).get('attributes') or {}).get('name')
            if isinstance(name, str) and name.strip(): credits.append(name.strip())
        date = attrs.get('releaseDate')
        if kind == 'tracks' and not date:
            albums = (resource.get('relationships', {}).get('albums') or {}).get('data') or []
            if len(albums) == 1:
                date = (included.get(('albums', albums[0].get('id')), {}).get('attributes') or {}).get('releaseDate')
        yield {'title': title.strip(), 'artists': credits, 'date': date, 'kind': kind}


class CatalogueVerifier:
    def __init__(self, client_id=None, client_secret=None, *, catalog=None, clock=time.monotonic):
        self.clock = clock
        self.budget = BudgetOpener(clock=clock)
        # New application token owner. No user refresh token, vault or player reference.
        self.catalog = catalog or TidalCatalog(client_id, client_secret, opener=self.budget)

    def verify(self, plan, prompt, context, deadline):
        years = explicit_years(prompt, context)
        if not plan['suggestions']:
            return {**plan, 'constraints': retained_constraints(plan['constraints'], years, prompt)} if years != 'ambiguous' else plan
        self.budget.deadline = min(deadline, self.clock() + 8)
        if years == 'ambiguous':
            return {**plan, 'summary': 'Which release-year range should I use?', 'suggestions': [],
                    'warnings': ['The request contains more than one release-year range.']}
        accepted, rejected, missing, unavailable, unsupported = [], 0, 0, False, False
        for choice in plan['suggestions']:
            if self.clock() >= self.budget.deadline:
                unavailable = True
                break
            title, artist, kind = choice['title'], choice['artist'], choice['kind']
            if kind not in ('artists', 'albums', 'tracks') or (kind != 'artists' and not artist):
                rejected += 1
                unsupported = unsupported or kind == 'playlists'
                continue
            query = title if kind == 'artists' else title + ' ' + artist
            if len(query.encode('utf-8')) > 256:
                rejected += 1
                continue
            try:
                data = self.catalog.search(query, kind).get('data') or []
                data = [data] if isinstance(data, dict) else data
                if not data:
                    rejected += 1
                    continue
                page = self.catalog.page(data[0]['id'], kind, include_albums=kind == 'tracks')
                match = None
                absent_date = False
                for item in candidates(page, kind):
                    if normalized(item['title']) != normalized(title) and normalized(base_title(item['title'])) != normalized(title): continue
                    if kind != 'artists' and normalized(artist) not in {normalized(a) for a in item['artists']}: continue
                    if years:
                        try: year = datetime.date.fromisoformat(item['date']).year
                        except (TypeError, ValueError):
                            absent_date = True
                            continue
                        if not years[0] <= year <= years[1]: continue
                    match = item
                    break
                if match is None:
                    rejected += 1
                    missing += int(absent_date)
                    continue
                # Use only observed public metadata; no model IDs or original-release claims.
                matched_artist = '' if kind == 'artists' else next(a for a in match['artists'] if normalized(a) == normalized(artist))
                observed_title = base_title(match['title']) if normalized(base_title(match['title'])) == normalized(title) else match['title']
                clean_query = observed_title if kind == 'artists' else observed_title + ' ' + matched_artist
                if len(clean_query.encode('utf-8')) > 256 or any(normalized(x['query']) == normalized(clean_query) and x['kind'] == kind for x in accepted):
                    rejected += 1
                    continue
                reason = 'Artist name matched in the catalogue.' if kind == 'artists' else 'Title and credited artist matched in the catalogue.'
                if years: reason += ' Catalogue release date: ' + match['date'] + '.'
                accepted.append({'query': clean_query, 'kind': kind, 'reason': reason})
            except (CatalogError, TimeoutError, OSError, KeyError, TypeError, ValueError):
                unavailable = True
                break  # Includes rate limits: do not retry or continue fanout.
        warnings = ['Catalogue identity is checked; mood, acoustic character and vocal content are not verified from audio.']
        if unsupported: warnings.append('Verified playlist discovery is not supported yet. Use playlist catalogue search.')
        if years: warnings.append('Era checks use catalogue release dates; these may describe an edition rather than the original recording.')
        if rejected: warnings.append('Some suggestions were omitted because their identity or requested release period could not be verified.')
        if unavailable: warnings.append('Catalogue verification was unavailable for some suggestions. Try again later.')
        elif missing: warnings.append('Missing catalogue dates were not treated as proof of the requested era.')
        summary = intent_summary(prompt, context)
        if not accepted:
            summary = clipped_text(summary, 970) + '\nNo verified matches yet.'
        return {'summary': summary, 'suggestions': accepted,
                'constraints': retained_constraints(plan['constraints'], years, prompt), 'warnings': warnings[:4]}
