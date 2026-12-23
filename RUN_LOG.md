# Avatar evaluation · Private run record

Copy the section for your study into a private folder. Remove identifying information and check permissions before sharing any evidence.

## TOON-01 · One frozen asset

Use one record per planned attempt, including delivery failures. See the [full protocol](studies/toon-01/PROTOCOL.md) for the fixed prompt, evidence, timing and adjudication rules. Keep the identity key separate from reviewer materials.

| Field | Record |
| --- | --- |
| Attempt ID, block, order, repeat, anonymous asset ID | |
| Character ID, source hash, author and permission record | |
| Rights for AI processing, transfer, modification, display and redistribution | |
| Front drawing, visible scope and annotations | |
| Withheld references, excluded views and predeclared reasons | |
| Fixed prompt ID and hash, input hash, blank project hash | |
| Model provider, exact ID, snapshot, inference settings, seed support | |
| Agent, tools, versions, permitted network access, agent count | |
| OS, CPU, GPU, RAM, VRAM, driver and resource limits | |
| Blender build, Python, add-ons, renderer, colour management | |
| UTC start and end, elapsed seconds by monotonic clock, 7,200 s limit | |
| Tokens, cost, compute, retries, human interventions, exceptions | |
| Delivery state, frozen project hash, resources, open and re-render checks | |
| Camera, crop, transform, reference alignment, mask preparation | |
| Output hashes, kit commit, full commands, diagnostic scope | |
| Turntable, right side, obliques, clay and wireframe evidence | |
| Review sheets, disagreements, adjudication, edit timings and evidence | |
| Motion clipping and cleanup time if independently measured, otherwise NA | |
| Failure ID, first angle or frame, steps, expected vs observed, evidence | |
| Deviations, disclosure permissions and public evidence IDs | |

### Silhouette diagnostics

Record each region separately. A missing reference yields NA. A missing required output is a defect. Log the failure and the command error even if there is no CSV. A front-only diagnostic does not establish multi-view delivery.

| Region | View | Reference available | Comparable | Output available | Missing reason | IoU | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Character | Front | | | | | | |
| Character | Left | | | | | | |
| Character | Back | | | | | | |
| Hair | Front | | | | | | |
| Hair | Left | | | | | | |
| Hair | Back | | | | | | |

## Original paired pilot · First and revised

Copy this form into your private run folder before testing.

| Field | Record |
| --- | --- |
| Run ID and date | |
| Character ID and source permission | |
| Views withheld for scoring | |
| Model, tool versions and settings | |
| Prompts, seed and time budget | |
| Blender camera scale, pose and crop | |
| Unity clip, frame range, speed and rig | |
| Predefined cleanup acceptance checks | |
| Reviewer and order of review | |
| Human interventions | |
| Failures, exclusions, and reasons | |
| Files cleared for public release | |

| Measurement | First | Revised | Difference |
| --- | --- | --- | --- |
| Front IoU | | | |
| Side IoU | | | |
| Back IoU | | | |
| Clipped frames / frames reviewed | | | |
| Clipping rate (%) | | | |
| Manual cleanup (min) | | | |

### Visual review

- Which shapes changed when the camera moved?
- Did either version lose an important detail from the front drawing?
- Did any pose reveal a failure that the silhouettes missed?
- Which manual fixes took the most time?
