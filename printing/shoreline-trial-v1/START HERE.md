> **Superseded, 6 December 2026:** The user has skipped this separate trial. Use the full River Stone prototype pack in `3D Printing/02 - Full River Stone prototype`. The following sample instructions are preserved as history and are not a prerequisite.

# River Stone / current print trial

Prepared 6 December 2026. Approved Drift pool shoreline, blended 1.5 mm rise and microphone opening. **This is the frame/retainer test, not the full stone enclosure.** Zero front spacers.

## Choose one print option

- **First trial:** open `01 - Complete trial plate.stl`. It contains the frame and both keeper bars. Estimated 1 h 47 min / 30.28 g including support.
- **If you already have the keeper bars:** open `02 - Frame only.stl` and reuse them.
- `03 - Keeper bar - print two if needed.stl` is a spare/individual part. Do not print it again if using the complete plate.

`Design and microphone detail.png` shows the actual engineering geometry. The reference 3MF is provided for settings/layout inspection; select your own filament and plate profile and reslice it before use. It carries the inherited Generic PLA bed-temperature warning (55 C bed versus that profile's 45 C vitrification value). No printer has been contacted.

## Slice and print

Bambu P1S / 0.4 mm nozzle. Use the same PLA as the successful fit sample. Keep 100% scale and the supplied orientation. Use 0.10 mm layers, 0.20 mm first layer, three walls and 15% infill.

The raised bank is face-down at bed height. Enable normal automatic support, build plate only, with a 0.20 mm top gap, three interface layers and 0.25 mm interface spacing. Use a 3 mm outer brim. Support is needed beneath the flat exterior rim. Inspect the sliced preview: the microphone pocket must remain clear. The supplied reference slice was checked for part/support intrusion into its air passage.

Remove support/brim with the phone absent. Clear loose strings and burrs without changing the phone-contact ledge. Do not put adhesive, tape, foam or a membrane in the microphone passage.

## Assemble

Hardware: four M3 x 10 mm button-head screws, four ordinary M3 nuts, four soft 10 x 4 x 2 mm rear pads. Rear pads are not front spacers.

1. Without the phone, insert the nuts through the side pockets and check that both bars can reach their post tops with the screws fitted, then remove the bars.
2. Put two pads on each bar's underside: pad centres 15 mm from each end of the 98 mm bar. The 10 mm pad dimension runs across the 12 mm bar width; the 4 mm dimension runs along its length.
3. Seat the phone from behind, notch LEFT and Lightning RIGHT, with no front spacers. Hold it over a soft surface until the bars are fitted.
4. Start all screws loosely and bring the bars gently to the printed post tops. If significant resistance develops before they reach the posts, stop rather than squeezing the phone harder. Bars should stay straight. Check removal again.

## Report these results

- Notch fully hidden straight on and at normal seated/side angles; appearance of the rise and shaded inlet.
- NOW, Library and quiet-water readability, scrolling and edge touch. Report clipping in the current app; its layout was not changed by this hardware work.
- Bare-phone versus fitted voice search at the same distance/position/volume, repeating the same five queries. Note missed words or extra attempts.
- Both bars reaching their stops without force, no rocking or rattle, and clear buttons/Lightning access.

For an additional audio comparison, record with both camera modes while speaking toward the notch end, bare then fitted; compare sound, not the covered front-camera image. This follows [Apple's microphone check](https://support.apple.com/en-ie/101600). It does not prove which microphone the controller app selects. Do not tape over other microphones to isolate one.

The full shell remains pending these physical results and later closed-shell acoustic/thermal checks. No further measurements or spacer trial are needed now.

## Folder and version

The tracked print pack is `printing/shoreline-trial-v1` in the NDX2-Controller repository. A matching convenience copy is published at the top of the shared project under `3D Printing/01 - Shoreline and retainer trial`. File hashes are in `file-manifest.json`. Engineering sources and detailed checks remain under `docs/hardware/river-stone/iphone-mount/shoreline-trial-v1` in the repo. `tools/package_iphone_shoreline_print.py` refreshes both copies without deleting older trials.
