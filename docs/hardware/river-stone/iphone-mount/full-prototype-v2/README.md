# Organic River Stone / full prototype v2

6 December 2026. This replaces the rejected flat-front v1 with [shell v4](../shell-study-v4/README.md). Print the full enclosure directly; the user has skipped separate alignment and retention samples.

[Current print guide and files](../../../../../printing/organic-river-stone-prototype-v2/START%20HERE.md). Shared-project mirror: `3D Printing/03 - Organic River Stone prototype`.

![Actual assembly and orientation](prototype-build-guide.png)

## Upright preparation

The shell prints table-base down to keep the visible curved banks off a face-down support bed. P1S / 0.4 mm / Generic PLA reference: 0.16 mm layers, three walls, 15% infill, normal automatic internal supports and a 5 mm brim. The project includes a local **support blocker** around the microphone passage. It excludes support only; the printed geometry is unchanged. Open the supplied 3MF as a project, select actual filament/plate and reslice, retaining the modifier.

| Plate | Estimated total time | PLA |
|---|---|---|
| Upright organic shell, with microphone blocker | 13 h 3 min 5 s | 423.68 g |
| Cover and two keepers, supports off | 1 h 47 min 58 s | 63.02 g |
| Total | 14 h 51 min 3 s | 486.70 g |

This prioritizes visible-face support avoidance over the shorter face-down route. Internal/lower-body support removal and the small unsupported microphone roof remain full-prototype observations. The unmodified automatic-support slice put support in the air passage; it is not the released project.

[Actual toolpath check](base-down/toolpath-review.json) registers the slice against the first model layer (maximum residual 0.02743 mm). No model/support path enters the checked air core. All printing paths fit the P1S and clear the excluded corner. The saved 3MF retains the support-blocker part. Profile, mesh and G-code hashes are recorded in [slice-result.json](base-down/slice-result.json); G-code stays local. The inherited Generic PLA bed warning remains visible.

![Actual model and support layers](base-down/support-and-layer-review.png)

## Reproduction

Run `tools/prepare_iphone_full_prototype.py --revision v2 --orientation base-down` (injects and reslices the support modifier), and `--orientation parts` for the unchanged second plate. Then run `tools/review_iphone_full_prototype.py --revision v2 --orientation base-down`, `tools/render_iphone_full_prototype.py --deps <runtime> --revision v2 --orientation base-down`, and `tools/package_iphone_organic_prototype.py --orientation base-down`. The packaging tool checks current source/output hashes and passes before copying the repo and shared-folder deliveries.

The approved v6 app-boundary contract remains unchanged. No printer job, physical print or acoustic/thermal pass is claimed. The current exterior should be judged against the actual-STL comparison, with physical finish and usability assessed on the full assembly.
