---
name: stage-design-to-3d
description: Convert a stage reference or scenography brief into a navigable Three.js scene, spatial breakdown or camera study. Use for theatrical staging and viewpoint analysis.
---

Separate visible evidence from inferred depth and materials. If only a brief exists, label dimensions as design choices. Preserve the requested deliverable and language.

1. Define the audience center, stage width and coordinate axes. Record the silhouette, occluders, walkable surfaces and destinations. Use relative units when scale is unknown.
2. Block out the opening and ground first. Place a target behind each intended opening. Inspect from the house, threshold and reverse view before detailing. Model real apertures wherever a camera must pass.
3. For an implementation, reuse the project renderer or build a Three.js scene with a resize handler, labeled viewpoint controls, keyboard reset and a WebGL fallback. Keep navigation heights consistent with visible surfaces. Instance repeated opaque props and check transparent layers from both sides.
4. Deliver a runnable entry point when requested, record camera positions and report which views were actually tested. Keep estimated dimensions out of construction drawings.

### Worked example

For a garden 12 units wide with the audience at positive Z, use a gate at (-3, 1.5, 0) with radius 1.5. Test the eye path from (-3, 1.5, 5) through the opening to (-3, 1.5, -2). Turn back toward positive Z. A solid wall behind a decorative ring fails this check. Only after the passage works, add willow branches along the top edge.
