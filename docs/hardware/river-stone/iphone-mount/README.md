> **Latest direction - original-design-led Claude rebuild, 6 December 2026:** The user says the latest body is better but still too bulky around the screen, and asks to give Claude the original design and let Claude build it. Start with `docs/handovers/claude-river-stone-original-design/START HERE.md` (shared copy: `Claude handover - River Stone`). The original approved image is the visual authority; v5/prototype-v3 is a mechanical reference checkpoint, not an accepted final appearance or the required starting surface. Preserve the proven zero-spacer local phone fit, v6 opening and microphone access while allowing a fresh body and internal layout. This handover changes no CAD. Earlier current-release descriptions below are historical.

> **Current whole-body replacement - 6 December 2026:** The user rejected v4/prototype-v2 as too boxy and requested continued refinement against the original River Stone reference, considering diagonal placement. Use `shell-study-v5`, `whole-form-v5/J`, `full-prototype-v3` and `printing/river-stone-whole-form-prototype-v3`, mirrored to `3D Printing/04 - River Stone whole-form prototype`. The entire oval body, offset crown, curved underside and new oval cover are rebuilt. Phone and keepers move together (16 mm rearward, 14 mm lower); the passed zero-spacer local fit and v6 boundary remain. Final exported geometry, phone/service, containment, acoustic-route, wall-sampling and actual diagonal toolpaths are checked. Folders 02 and 03 are withdrawn. Open the shell 3MF as a project, choose actual filament/plate, and reslice. Full prototype only; no new trial gate, physical acoustic/thermal acceptance, app implementation or printer action is inferred. Earlier current-release statements below are historical.

# iPhone 11 / original 01 River Stone

Updated 6 December 2026 with the user’s fresh fit result: perfect fit, no spacers. Active hardware: **iPhone 11 + UGREEN 25683 power bank**. Waveshare remains [parked fallback](../fallback-waveshare.md). Physical design only; no app or firmware changes in this work.

![Original 01 — sole exterior reference](../original-01.png)

## Current baseline

| Item | Current state |
|---|---|
| Body fit | **snug-frame-0p20 physically passed**, 0.20 mm per side |
| Aperture | **Approved v6 Drift pool** within the passed 138.9 × 63.7 mm envelope; physical shoreline trial pending |
| Earlier aperture | R6.5 frame physically fit-passed; retained as source/history for the new organic opening |
| Bank | **UGREEN 25683**, 147 × 72 × 28 mm; model confirmed by supplied handover |
| Recess | **Zero spacers selected**, nominal 1.2 mm lip recess; actual depth not measured |
| Microphones | Must remain unobstructed; mounted acoustic performance untested |

The earlier R3 paper pass is superseded by the later printed corner observation. R6.5 follows a circular approximation to the display corner, not an Apple mechanical drawing. The source assumes centred display registration. Manufacturing/fit play and display offset can consume the calculated margin; do not treat the handover’s 0.2 mm offset analysis as a complete tolerance stack. No repeated body-fit print is required, but corner concealment must still be observed on the eventual enclosure.

## Current working shell

**Current exterior, 6 December:** [Shell v4](shell-study-v4/README.md) replaces the rejected broad flat front with curved banks and rounded shoulders. Exact v6 opening and zero-spacer seating are retained; new phone/service, wall and slice checks pass. Shell v3 and v1 printing files are historical.

**Next physical step: [organic full prototype v2](full-prototype-v2/README.md).** Use the upright shell project with its microphone support blocker, then the cover/keeper plate. Approximately **14 h 51 min / 487 g PLA** total. Shared folder: `3D Printing/03 - Organic River Stone prototype`. The flat-front folder 02 is withdrawn. No preliminary sample, new alignment measurement or front spacer is required.

## Files and provenance

- [Printed v3 source models](sample-v3/README.md): original R3 STL/STEP and imported validation, preserved as history.
- [Corrected v3r1](sample-v3r1/README.md): R6.5 opening, same 0p20 body wall; user reports perfect fit without spacers on 6 December.
- [Compact packaging study](compact-layout-v1/README.md): candidate bounds, STEP volumes and clearance report.
- [Paper aperture](mask-trial.svg), [interface section](interface-section.svg) and [earlier planning layout](mounting-layout.svg).
- [Supplied handover](handover-2026-09-28.md): historical source; its request to confirm the printed variant is resolved by the supplied README and user clarification.

The community iPhone STEP is not Apple-certified. Its SHA-256 was independently checked against the handover: ab204f6316407f9c7d9d6a7ec7a97fdd5a2abde12e56e619c3cbceff6474a561. Source URL and imported measurements are in sample-v3/iphone11-reference-check.json. The phone STEP is not redistributed. Imported validation is distinguished from checks run on the new revision.

## Fit and protected spaces

Use the passed snug outline on the body, with generous non-contact relief around hidden features. Do not require precise physical button or camera measurements merely to reproduce the community geometry.

| Feature | Design reservation |
|---|---|
| Camera | 31.1 × 34.3 mm footprint; 5 mm behind back glass; no contact |
| Buttons | Span plus 3 mm each end; at least 3 mm from enclosure material |
| Lightning/grilles | 52.8 mm end opening; plug and cable envelope still adjustable |
| Top/earpiece end | 36 mm opening; acoustic performance not established by its width |
| Perimeter | Passed 0.20 mm snug-fit allowance, outside relief zones |

Mount from behind/underneath. No force on active glass, camera or phone battery; future keeper screws must close on cradle hard stops. Keep rear camera microphone, front/notch inlet and connector-end openings clear, with short open routes to room air. Interrupt any light-seal gasket at the acoustic paths. Openings must remain above table contact level. An open sample does not establish the performance of the eventual closed stone.

The supplied v3 coordinates put the top end at local +X, unlike the earlier screen-front convention. The compact study explicitly rotates it to notch-left / Lightning-right. Do not mix coordinate conventions when adding reliefs.

## Bank and cable

Use the UGREEN 25683 intact in a separate serviceable restraint. The handover reports 435 g ±5 g, two USB-A outputs and one USB-C bidirectional port; these are supplied manufacturer-reference data, not measurements repeated here. Keep a heat escape path and separation from the phone. Charging behaviour, runtime, temperature and any concurrent charging/output remain untested.

Route the lead behind the phone after its plug exits. The old 25 mm per-end allocations are historical guesses, not design requirements. The compact study exposes an adjustable plug-length parameter and clearly labelled cable-turn/bank-port boxes. User-measured Lightning plug: 18 mm length × 8.25 mm width × 5.25 mm height, interpreting length as plugged-in phone-edge to flexible cable. See cable-measurements.json. Shell v2 incorporates the measured plug and current routing assumptions; earlier study exports remain historical. As of 24 October, use a 4 mm cable allowance with loose routing space and assume the front USB port. No cable-diameter or precise port-position measurement is required to continue; assembly/bend clearance remains to be checked. No native Fusion design is claimed.

## Next physical work

Complete the compact curved shell and service/retention details using original 01, then verify aperture registration and microphone pickup with the enclosure assembled. Preserve the body-fit pass; do not repeat that trial just to change corner masking. Retention, touch at the final recess, thermal behaviour and mounted microphone recordings remain open.
