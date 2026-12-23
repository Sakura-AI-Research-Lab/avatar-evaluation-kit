# One drawing, three views

**Status** · Proposed pilot, version 0.1 · 22 December 2026

## Research question

Can one revision guided by a turntable render and an animation test improve a character’s side or back silhouette while preserving the front view? Does that revision reduce clipping and manual cleanup time?

## Design

1. Select three original or licensed character sheets with consistent poses. Document usage rights. Retain the side and back illustrations for evaluation. Withhold them from the modeling and revision steps.
2. Give the modeling system the front drawing and a fixed modeling prompt. Record the system, build, settings, time budget, and any human input. Save the original Blender project, geometry, rig and materials.
3. Render the first mesh with fixed orthographic cameras. Export a turntable and a clip of the character turning its head and raising an arm. Allow one revision using these outputs. Save the revised project separately.
4. Render front, side and back images of both versions with the same camera origins, scale, crop, lighting and pose as the references. Export masks with a transparent background or use white on black. Fix all alignment rules before looking at differences.
5. In Unity, replay the same animation on both assets with identical camera and rig settings. Review each frame for visible hair or clothing intersections. Count a frame only once. Have a reviewer time manual repairs on untouched copies using the same acceptance checklist. Alternate the order of the versions between characters.
6. Run the offline comparison tool. Record failures, missing data and protocol changes before interpreting scores.

## Outcomes

For each character, report all three silhouette IoU scores before and after revision. Use the shared foreground area divided by the area in either mask. Note front-view losses separately even if the other views improve. Show the proportion of inspected frames with visible intersections and minutes of hands-on cleanup. A change is the revised value minus the first value. Use percentage points for differences in clipping rates.

High silhouette agreement cannot establish correct topology, skinning, depth, textures or artistic quality. Inspect the source meshes and renders alongside the scores. Treat the three cases as exploratory.

## Release practice

Mark synthetic fixtures, planned tests, observations and interpretations separately. Publish the prompt, tool versions, evaluation settings and any known exclusions with results when permitted. Share references, renders and project files only when their terms allow it. Keep private identities, messages, account data and credentials out of releases.
