# Claude handover: build the original River Stone design

## Start with this image

![Original approved River Stone design](01%20-%20Original%20River%20Stone%20design.png)

**This original approved appearance is the visual authority. Build the enclosure from it.**

The user's latest direction is: "focus on giving the original design and letting Claude build that". The previous CAD is better than earlier versions, but still has too much bulk around the screen. Its exterior is not the starting shape for this build.

## Build brief

Create a home-3D-printable iPhone 11 enclosure that closely captures the original River Stone: a softly water-worn body, restrained asymmetry, flowing shoulders and a slim, softly blended surround. The display should occupy the generous proportion of the visible face shown in the image. The whole object should look at home on a luxury living-room coffee table.

Develop fresh body surfaces and internal packaging from the image. Choose the modelling method you consider best. The previous body's dimensions, crown, phone placement, tilt, cover and fastener arrangement are implementation choices you may revise. Preserve the proven local phone fit and required clearances while doing so. Treat the image as an appearance reference, not a dimensioned manufacturing drawing.

Keep these established requirements:

- iPhone 11, landscape, mounted from behind/inside so the phone edges and notch are concealed. The physical fit passed with **zero front spacers**; retain that fitted interface at its original scale.
- Preserve the agreed v6 Drift pool screen boundary and useful screen area. Reduce surrounding case bulk by designing the body around that opening. Keep touch access and seated readability.
- Voice search must work. Use the sourced microphone location and provide a connected acoustic path to room air. Preserve other microphone routes. Front optics may be covered. The reference shows a softly blended 1.5 mm local rise and a shaded inlet at the left shore.
- Accommodate the selected **UGREEN Nexode 20000mAh PD 20W QC power bank, model 25683**, the measured charging plug and serviceable cable routing.
- Home printer: **Bambu P1S, 0.4 mm nozzle**. Consider diagonal bed placement freely. Favour straightforward assembly and minimal post-processing. The finished object stays on the table.

## Work through to a buildable result

Compare actual CAD views with the original image at similar viewpoint and scale. Evaluate the outer silhouette, display-to-body proportion, top/bottom/side surround and the way the surfaces roll into each other. Continue refining the full body until the likeness is strong. Review the final exported shell again after all mechanical cuts; an exterior-only render is insufficient.

Produce editable modelling sources, a full-prototype STL/3MF package, actual CAD comparison images and clear assembly/printing instructions. Check the fitted phone, notch concealment, acoustic connectivity, bank/cable clearances, retention, service access, mesh integrity, wall thickness and final sliced bed/support layout. Existing checks are useful examples, but must follow the new geometry and coordinate transforms.

Proceed until user input is genuinely needed. The user has already waived separate repeat phone-fit and microphone-alignment samples: work towards the complete prototype. Distinguish geometric checks from physical voice, finish and thermal performance.

## Workspace and repo

Give Claude access to this whole project folder so the mechanical references are available:

`C:\Users\lewis\OneDrive - Rocket Consulting Ltd\AI and GPT\Codex & Claude CoWork\Naim NDX2 Controller`

Work in the Git repository:

`C:\Users\lewis\OneDrive - Rocket Consulting Ltd\AI and GPT\Codex & Claude CoWork\Naim NDX2 Controller\local\river-stone-shell-repo`

Remote: https://github.com/LeweeLewee/NDX2-Controller

Existing geometry checkpoint: `e33118a` on `main`. Inspect the live working tree and repo instructions before editing; preserve concurrent work. Keep the repo updated and put the new print release in a fresh numbered folder beneath `3D Printing`. Preserve earlier versions as history. This task concerns the physical enclosure; no app implementation or printer-job submission is requested.

Read [TECHNICAL REFERENCES.md](TECHNICAL%20REFERENCES.md) when you need dimensions, proven interfaces or validation tools. That file supplies engineering evidence, not an alternative visual brief.
