# Blender to UE5 Skeletal Rigging & Character QA Checklist

A 5-gate verification standard for exporting complex cloth/hair characters from Blender (`bpy`) to Unreal Engine 5.

## 1. Modular Part & UV Separation
- Separate meshes/material slots for: `Head/Eyes/Lashes`, `Hair` (front/side locks/back strands/braids), `Body/5-Finger Hands`, `Upper Garment`, `Layered Skirt`, `Footwear`, and detached socket `Weapons/Shields`.

## 2. UE5 Standard Skeleton + Twist Bones
- Match UE5 Quinn/Manny retarget hierarchy (`root -> pelvis -> spine_01..05 -> neck -> head`).
- Always include deformation twist bones: `upperarm_twist`, `lowerarm_twist`, `thigh_twist`, `calf_twist`.
- Define dedicated weapon/shield sockets aligned to grip axes.

## 3. Cloth & Long-Hair Anti-Clipping Chains
- **Skirt**: 8-direction bone rings x 3-4 segments with thigh weight blending, ready for `AnimDynamics` / `Chaos Cloth`.
- **Long Hair**: Independent side-lock, braid, and back-hair chains with shoulder/back capsule colliders.

## 4. 5-Gate Pre-Ship QA
1. Orthographic 36-view PBR / Clay / Backface render check.
2. Extreme 6-pose ROM test (Guard, Full Swing, Sprint, Jump, Crouch, Hit-React) with zero severe clipping.
3. 4-way hand-grip and facial blendshape close-up verification.
4. Headless UE5 import with zero skeleton/physics asset warnings.
5. Automated weight-stretch ratio check (`max stretch <= 1.5x` across rotation tests).
