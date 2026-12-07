# NDX2-Controller — Still Water

**Current software, 7 December 2026:** native iPhone 11 app **TestFlight 0.1.0
(47.1.0)** is released and user-tested, with the bridge hosted on the Home Assistant
Pi. Native Naim TIDAL playback remains mandatory. Start a new software chat with
[the current handover](docs/current-software.md) and [open work](docs/open-issues.md).

The software branch is **codex/still-water-live-beta**, released source
`a474da720b01de6b17e6ebeaba896eef653faa58`. Main/physical-design work and old desktop
or ESP32 prototypes are not this release. Preserve the old dirty prototype checkout.

User reports finding-music animation/navigation, quiet water and saved-status
correction PASS; voice selection quality is provisional. The current activity is
ordinary use, with feedback expected after a couple of days. The play triangle's
optical alignment is a low-priority open issue; no new build is required now.

[Closeout audit and copyable new-chat starter](docs/software-closeout-2026-12-07.md).
[Release validation](docs/still-water/voice-search-refinement.md).
[Historical continuation](docs/continuation-history-2026-12-07.md).

The frozen `software-feasibility-v1` desktop/ESP32 checkpoint and older M2 documents
are retained history. They do not supersede the released iPhone/Pi runbooks or enable
collection writes in the current read-only Pi integration.

## The product

- Compact form with flexible proportions, bespoke touch interface and a substantial, well-finished 3D-printed enclosure.
- Selected hardware: iPhone 11 and UGREEN Nexode 20000mAh PD 20W QC Power Bank (D030). Concealed mounting and exact bank variant/fit are being resolved; physical validation is outstanding.
- Large rechargeable battery and deliberate weight; cable-free use on the coffee table.
- Weeks of standby is a target, not a measured specification.
- Full TIDAL browsing and native playback; other sources can follow.

**The NDX 2 must use its native Naim TIDAL playback path.** The controller and any supporting Pi handle commands and metadata, never audio relay or transcoding. Alternative playback protocols do not satisfy this requirement.

## Documentation

For historical physical-design planning, see the [detailed-design plan](docs/detailed-design-plan.md), [display selection history](docs/hardware/display-comparison.md), [deployment design](docs/deployment-design.md) and [physical interaction trials](docs/interaction-design.md).

| Document | Purpose |
| --- | --- |
| [Updated design concept](docs/design-concept.md) | Historical Waveshare concept; current hardware is D030 |
| [Voice and AI discovery](docs/voice-discovery.md) | Describe a mood, refine suggestions and explore native TIDAL content |
| [Native iPhone voice search](docs/ios-voice-search.md) | On-device speech, permissions, cancellation and phone acceptance checks |
| [TIDAL collection](docs/tidal-library.md) | Real hearts, library saves, account connection and Back navigation |
| [Prototype UI](docs/prototype-ui.md) | Run the 800 × 480 demo and configure the experimental live bridge |
| [Product brief](docs/product-brief.md) | Requirements, constraints and unresolved choices |
| [River Stone enclosure](docs/hardware/river-stone/README.md) | Stationary original 01 concept, dimensioned packaging and build constraints |
| [Hardware and parts BOM](docs/hardware/README.md) | Design baseline, parts, sourcing and validation |
| [Architecture](docs/architecture.md) | Control path, responsibilities and integration boundaries |
| [Evidence](docs/evidence.md) | What the live tests actually established |
| [Decisions](docs/decisions.md) | Agreed decisions and their rationale |
| [Roadmap](docs/roadmap.md) | Work and acceptance criteria for the next prototype |
| [Portable desktop package](docs/m2-package.md) | Bundled runtime, launcher and external-state upgrades |
| [Host controller setup](docs/m2-setup.md) | Private pairing, status, read-only verification and local recovery |
| [Development](docs/development.md) | Running diagnostics, tests and keeping records |
| [Research record](docs/research/native-tidal-feasibility.md) | Detailed research and references |

## Tools

Python diagnostics and offline tests run on the host; Pi dependencies are pinned in the deployment package. Native iOS compilation/signing uses the GitHub macOS workflow; see the current handover. From the repository root:

```sh
python -m unittest discover -s tests -v
python tools/naim_native_probe.py NDX_IP --output local/naim-inventory.json
```

Replace `NDX_IP` with the streamer's private IPv4 address. The probe is read-only and saves a filtered interface inventory. It does not prove native playback by itself. See [development notes](docs/development.md) before using it.

Live reports and device-specific configuration belong in ignored `local/`. No credentials or raw network captures belong in Git. `tools/naim_client.py` is an experimental native control client; `tools/check_transition.py` is an explicit live playback test. Neither is production firmware. See the development notes for authorized live use.
