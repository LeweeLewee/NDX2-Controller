# River Stone: whole-body reconstruction

The user rejected the v4 / prototype-v2 body as too boxy and asked for continued comparison with the original River Stone reference, considering diagonal bed placement. This revision replaces the underlying envelope, rather than adding a rounded surround to it. The original approved concept remains the appearance authority; the new mesh is an engineering interpretation, not a claim that a raster concept supplies exact surfaces.

## Form evaluation

Several oval-body studies were built and reviewed from seated, straight-on and three-quarter views. Wider early versions left excessive shoulder material; narrower versions exposed the old phone position. The phone and its entire cradle therefore move 16 mm rearward and 14 mm lower than v4. Local fitted dimensions, 50-degree screen angle and zero spacers remain unchanged.

The selected J envelope uses oval horizontal sections, a crown offset to the left, a gently descending right shoulder, and a curved lower body. The upper and lower profiles are independently curved. A continuously deepening front profile rolls into the side body. The old superelliptic rectangular envelope, broad planar front and rectangular underside cover are not reused.

The complete engineered shell was reviewed again after all internal cuts. This caught and removed an obsolete rectangular aperture cut and a crown breakthrough which were not apparent in the exterior-only study. Checks now require containment of the full fitted frame and the front pocket band. The final shoreline lip is registered to the actual cut boundary so triangle interpolation does not create a scalloped rim.

![Reference and actual exported geometry](engineered-form-review.png)

The image above is rendered from `../shell-study-v5/shell.stl`. The green surface is a rounded glass proxy, not a revised app interface. Flat colours make the actual curvature visible; no generated stone texture or render displacement is used to disguise the geometry. The exact v6 aperture control curves and software insets remain the active app contract.

## Reproduce

Run `tools/iphone_pebble_form.py`, then `tools/iphone_whole_form_shell.py --deps <CadQuery runtime> --form J`. Render the engineered STL with `tools/render_iphone_pebble_form.py --deps <VTK runtime> --selected J --engineered`.

`J/form-parameters.json` and the double-precision source meshes record the selected envelope. Earlier A-I exploration assets are archived locally under `local/whole-form-exploration`; they are not print candidates. The full release and fresh verification are under `../full-prototype-v3` and `../shell-study-v5`.
