# UE5 Indie QA Toolkit

Lightweight, zero-dependency Python utilities and production architecture specifications for **Unreal Engine 5.x** & **Blender (`bpy`)** indie game teams.

> **Goal**: Bring studio-grade automated regression checks, C++-driven Niagara VFX patterns, and Blender-to-UE5 skeletal rigging QA gates to small teams without heavy external dependencies.

---

## Included Tools & Guides

| Component | Path | Purpose |
|---|---|---|
| **WBP Orphan-GUID Log Auditor** | [`tools/check_wbp_guid_log.py`](tools/check_wbp_guid_log.py) | Detects deleted WidgetBlueprint variable GUIDs (`WidgetBlueprintCompiler` `ensureAlwaysMsgf`) that cause multi-second GameThread hitches on `LoadSynchronous()`. |
| **Audio Multi-Variation Validator** | [`tools/check_audio_variations.py`](tools/check_audio_variations.py) | Verifies anti-machine-gunning `_01/_02/_03` multi-take WAV sets, sample rate, and clip-free headroom. |
| **C++ GAS + Niagara VFX Architecture** | [`docs/UE5_CPP_NIAGARA_VFX_ARCHITECTURE.md`](docs/UE5_CPP_NIAGARA_VFX_ARCHITECTURE.md) | Minimal-BP, C++ `GameplayCue` + `ENCPoolMethod::AutoRelease` + channel-packed multi-texture Master Material standard. |
| **Blender → UE5 Rigging QA Spec** | [`docs/BLENDER_TO_UE5_RIGGING_QA_CHECKLIST.md`](docs/BLENDER_TO_UE5_RIGGING_QA_CHECKLIST.md) | Twist bones, cloth/hair bone chains, 6-pose ROM clipping gate, and UE5 import zero-warning checklist. |

---

## Quick Start

### 1. Audit UE5 Logs for Orphan WidgetBlueprint GUID Hitches
```bash
python tools/check_wbp_guid_log.py path/to/Saved/Logs/MyGame.log
```
Exits with code `1` (CI-friendly) if any deleted variable GUID errors are detected, grouped by WidgetBlueprint asset and variable name.

### 2. Validate 3-Take Anti-Machine-Gunning Audio Sets
```bash
python tools/check_audio_variations.py path/to/Content/Audio/SFX
```
Checks that repeating SFX slots ship complete `_01`, `_02`, `_03` variations at `48kHz` with safe peak headroom.

---

## Roadmap
- [ ] Headless UE5 `-RenderOffScreen` MRQ & `ProfileGPU` budget gate runner
- [ ] Blender `bpy` automated 36-view PBR / Clay / Backface turntable & ROM clipping checker
- [ ] Pre-commit Git hook for UE5 `.uasset` ownership & LFS integrity

## License
Released under the [MIT License](LICENSE).
