"""Conservative exact-name catalogue path; never controls playback or guesses IDs."""
import datetime
import re

from tidal_catalog import CatalogError
from music_selection_verifier import (normalized, base_title, candidates, explicit_years,
                                      intent_summary, retained_constraints, clipped_text)


DESCRIPTIVE = re.compile(r'\b(?:like|similar|more|less|fewer|without|with|for|from|between|before|after|except|not|'
                         r'quiet|calm|chill(?:ed)?|relax(?:ing|ed)?|upbeat|danceable|acoustic|instrumental|'
                         r'vocal[s]?|female|male|evening|morning|mood|genre|playlist[s]?|jazz|classical|'
                         r'piano|electronic|ambient|rock|pop|folk|soul|music|recommend|suggest)\b', re.I)


def literal_target(prompt, context):
    text = re.sub(r'^(?:find|search for)\s+', '', prompt.strip(), flags=re.I)
    match = re.fullmatch(r'(?:artist|band)\s+(.+)', text, re.I)
    if match: return ('artists', match[1].strip(), '')
    match = re.fullmatch(r'(album|track|song)\s+(.+?)\s+by\s+(.+)', text, re.I)
    if match:
        return ('albums' if match[1].lower() == 'album' else 'tracks', match[2].strip(), match[3].strip())
    if context or len(text.encode('utf-8')) > 120 or len(text.split()) > 8 or not text or '?' in text:
        return None
    if DESCRIPTIVE.search(text) or re.search(r'\b(?:18|19|20)\d0[’\x27]?s\b', text):
        return None
    return ('bare', text, '')


class ExactCatalogueLookup:
    def __init__(self, verifier): self.verifier = verifier

    def lookup(self, prompt, context, deadline):
        target = literal_target(prompt, context)
        if target is None: return None
        years = explicit_years(prompt, context)
        if years == 'ambiguous': return None
        kind, title, artist = target
        if kind == 'artists' and years: return None
        query = title if not artist else title + ' ' + artist
        if len(query.encode('utf-8')) > 256: return None
        self.verifier.budget.deadline = min(deadline, self.verifier.clock() + 3)
        catalog = self.verifier.catalog
        kinds = ('artists', 'albums', 'tracks') if kind == 'bare' else (kind,)
        matches, date_missing, artist_ranks = {}, False, []
        wanted = normalized(title)
        try:
            data = catalog.search(query, kinds[0]).get('data') or []
            data = [data] if isinstance(data, dict) else data
            if not data: return None
            for category in kinds:
                if self.verifier.clock() >= self.verifier.budget.deadline: return None
                page = catalog.page(data[0]['id'], category, include_albums=category == 'tracks')
                for rank, item in enumerate(candidates(page, category)):
                    observed = normalized(item['title'])
                    base = normalized(base_title(item['title']))
                    if category == 'artists':
                        if observed != wanted or years: continue
                        artist_ranks.append(rank)
                        credit = ''
                    elif kind == 'bare':
                        credit = next((a for a in item['artists'] if normalized(base_title(item['title']) + a) == wanted or normalized(a + base_title(item['title'])) == wanted), None)
                        if credit is None and base == wanted and item['artists']: credit = item['artists'][0]
                        if credit is None: continue
                    else:
                        if wanted not in (observed, base): continue
                        credit = next((a for a in item['artists'] if normalized(a) == normalized(artist)), None)
                        if credit is None: continue
                    if years:
                        try: date = datetime.date.fromisoformat(item['date'])
                        except (TypeError, ValueError):
                            date_missing = True
                            continue
                        if not years[0] <= date.year <= years[1]:
                            date_missing = True
                            continue
                    observed_title = item['title'] if wanted == observed else base_title(item['title'])
                    result_query = observed_title + (' ' + credit if credit else '')
                    if len(result_query.encode('utf-8')) > 256: continue
                    identity = (category, normalized(observed_title), normalized(credit))
                    reason = 'Artist name matched in the catalogue.' if category == 'artists' else 'Title and credited artist matched in the catalogue.'
                    if years: reason += ' Catalogue release date: ' + item['date'] + '.'
                    matches.setdefault(identity, {'query': result_query, 'kind': category, 'reason': reason})
        except (CatalogError, TimeoutError, OSError, KeyError, TypeError, ValueError):
            return {'summary': clipped_text(intent_summary(prompt, context), 900) + '\nCatalogue lookup is unavailable. Please try again later.',
                    'suggestions': [], 'constraints': self.constraints(context, years, prompt),
                    'warnings': ['Catalogue lookup could not complete. No music was selected.']}
        if kind == 'bare' and artist_ranks and min(artist_ranks) > 0:
            # A lower-ranked exact artist can also be a plausible mistyping of
            # the leading artist. Let the intent step resolve that ambiguity.
            return None
        if not matches:
            if date_missing:
                return {'summary': clipped_text(intent_summary(prompt, context), 850) + '\nI could not verify this target in the requested release period.',
                        'suggestions': [], 'constraints': self.constraints(context, years, prompt),
                        'warnings': ['The matched identity has a missing or incompatible catalogue release date.']}
            return None
        if len(matches) > 1:
            # Catalogue identity alone cannot distinguish an artist from a
            # tribute with the same title, or an album from its title track.
            # Keep the AI intent step for ambiguity; never pick the first hit.
            return None
        warnings = ['Catalogue identity is checked; musical qualities are not verified from audio.']
        if years: warnings.append('Era checks use catalogue release dates, which may describe an edition.')
        return {'summary': intent_summary(prompt, context), 'suggestions': list(matches.values()),
                'constraints': self.constraints(context, years, prompt), 'warnings': warnings}

    @staticmethod
    def constraints(context, years, prompt):
        previous = [x.strip() for x in context.partition('\nKeep these preferences: ')[2].split(';') if x.strip()]
        return retained_constraints([x for x in previous if len(x.encode('utf-8')) <= 128][:8], years, prompt)
