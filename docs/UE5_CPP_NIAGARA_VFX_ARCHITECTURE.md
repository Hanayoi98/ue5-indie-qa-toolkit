# UE5 C++-Driven, Minimal-BP, Multi-Texture Niagara VFX Architecture

A clean separation of concerns for small Unreal Engine 5 teams building high-density stylized/semi-realistic combat VFX without bloated Blueprint graphs.

## 1. Layer Responsibilities

| Layer | Responsibility | Avoid |
|---|---|---|
| **C++ (`GAS` / `GameplayCue` / `AnimNotify`)** | Pooled spawning (`ENCPoolMethod::AutoRelease`), write-only `UNiagaraComponent::SetVariable*` injection (`User.ImpactDir`, `User.DamageScale`, `User.ShotIndex`), `bCanEverTick = false`. | Reading Niagara state back into gameplay; unpooled spawning during rapid fire. |
| **Niagara + Master Material** | Channel-packed multi-texture sampling, SubUV atlases, Dual-Sample FlowMap distortion, `Normalized Age` erosion + `SmoothStep` ember edges, layered GPU emitters. | Relying on 1-2 procedural shapes; using `Static Switch` nodes inside Niagara Master Materials. |
| **Blueprint (Minimal Data Binding)** | Assigning `UNiagaraSystem`, socket name, and base scale in Class Defaults / DataAssets. | Complex Blueprint timelines or tick-driven VFX logic. |

## 2. Channel-Packed Multi-Texture Bank
Pack related masks into a single RGBA texture to minimize texture samplers and cache thrashing:
- **R**: Soft radial / edge gradient mask
- **G**: Primary shape / detail noise
- **B**: Organic erosion / dissolve mask
- **A**: Extra alpha or SubUV blend mask

## 3. Master Material Rules
1. Replace `Static Switch` toggles with `Scalar Parameter (0/1) + Lerp` to preserve dynamic batching and prevent shader permutation explosion.
2. Use **Dual-Sample FlowMap** (`t` and `t + 0.5` staggered phases blended with a sine wave) for pinch-free fluid/mist motion.
3. Drive erosion via Dynamic Parameter mapped to `Particle.Normalized Age`, isolating the dissolving boundary with `SmoothStep` for glowing ember edges.
4. Separate GPU emitters by visual tier: Core Flash/Bloom, Directional Impact Cone, High-Drag Hero/Mid Debris (SubUV Atlas), and Curl-Noise Micro Sparks.
