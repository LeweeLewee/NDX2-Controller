# River Stone / organic exterior rebuild v4

6 December 2026. The user rejected the v3/full-prototype-v1 STL because its broad planar front did not represent the approved natural River Stone form. This revision replaces that face with curved banks and blends the complete exterior through the shoulders. It is a new mesh interpretation of the approved appearance image, not a claim that an image supplies a dimensionally exact surface.

![Actual STL comparison](organic-exterior-review.png)

The exact v6 Bezier opening is reapplied after exterior construction. The physically passed phone seat stays at zero spacers; cover and keeper files are byte-identical to v3. The local 1.5 mm microphone-bank contribution remains part of the front profile, with the original under-lip duct recut afterwards. Right/top/bottom aperture curves and software insets remain unchanged.

## Surface construction

`tools/iphone_organic_shell.py` uses the frozen uncut pebble source in `uncut-pebble-source.npz` and the v3 internal assembly. A continuous front height field rolls away from the aperture and blends into the original pebble. Only the bulk exterior is regularized on a 0.6 mm grid with a 1 mm Gaussian kernel and a 40-iteration windowed-sinc surface filter; the aperture, microphone cut and internal fit surfaces are applied/preserved separately. These are changes to exported vertex positions, not a render-only smoothing effect. The final assembly is simplified at 0.005 mm; the exterior intermediate uses 0.015 mm.

The new outer skin overlaps the old wall. An unintended sealed crown seam above Z100 is filled (56.34 mm3), outside hardware and acoustic reservations. A 0.001 mm trim at the hidden table datum removes coincident zero-thickness export faces. No blanket post-export mesh repair is used. The binary STL reloads unchanged as one watertight solid.

The old planar front measured 11,610.11 mm2; only 0.78 mm2 remains within the same plane/normal sampling criterion, a 99.993% reduction. The assembled extent is approximately 222.2 x 146.8 x 105.8 mm. The appearance renders use the same material, lighting and angle-weighted normals on both versions; vertex coordinates are unchanged by rendering.

## Fresh validation

- [Geometry report](organic-surface-validation.json): one watertight solid; zero microphone-core obstruction; zero new skin within the checked phone-seat region.
- [Phone and service positions](phone-collision-check.json): maximum nominal overlap about 0.000578 mm3, below the existing 0.001 mm3 numerical tolerance. Checked removal positions and L-key working poses pass; a continuous insertion/tool sweep is not proven.
- [Wall screen](print-audit.json): 1,024 rays; minimum sampled depth 1.900 mm, first percentile 1.999 mm and fifth percentile 2.400 mm. No samples below 1 mm; sampling does not prove the global minimum or supersede exact thin-feature dimensions.
- [Full prototype preparation](../full-prototype-v2/README.md): current upright slice, acoustic support exclusion and printing delivery.

No new physical fit, voice, finish or thermal acceptance is claimed. Reproduce the source with `python tools/iphone_organic_shell.py --deps <CadQuery/VTK runtime>`, then rerun the collision, wall and full-prototype tools. Mesh dependencies remain in the workspace runtime. The original outer STEP source and v3 remain preserved; this revision is an editable generator plus meshes, not a fused final STEP solid.
