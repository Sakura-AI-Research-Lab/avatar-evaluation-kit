# Sakura AI Research Lab · Study 01

## From one anime illustration to an editable, cel-shaded 3D character

**Public draft v0.2 · December 22, 2026 · Study pending. No experimental results yet.**

Given the same front-view illustration, the same prompt and two hours, which AI modeling workflow can preserve the character’s expression and art style, keep the character recognizable from other angles and let another artist make local edits?

The primary outcome is the proportion of qualifying submissions each workflow delivers within the time limit. We will also report six component scores, elapsed time, resource use and failure types. The sample sizes, weights and thresholds below are proposals for a pilot. We will lock them before formal testing.

### 1. Systems and sample

Three earlier Blender models made from the same illustration with Opus 5.5, Opus 5.6 and Astra 6.3 inspired this study. The front-view likeness and profile of the Opus 5.6 model stood out to the researcher. When a model looks faithful from the front, does the style hold up as it turns or after a local edit?

We treat those earlier files as exploratory records. We have yet to verify all timing units, prompts, hardware and software, exact model IDs, permissions and complete project files. We will leave the original times as recorded, assign no retrospective blind scores and keep those examples separate from the new results. Anyone who has seen an earlier model of a character will be excluded from formal review of that character.

| Pilot design | Plan to lock before testing |
| --- | --- |
| Artwork | Three new characters. A has short hair and expressive eyes and brows. B has layered long hair and asymmetric accessories. C wears dark clothes and has bold outlines and distinct shadow regions. All three need a recognizable expression, hair color, hair layers and strong outer lines. |
| Framing | The main group uses front-facing, full-body drawings with a natural standing pose, visible limbs and similar resolution and framing. Half-body references form a separate group. Assess only the visible area and report that group separately. |
| Reference views | We recommend at least one character with a front view alone and one with additional side and back drawings by the artist that can be aligned. For a given character, all systems see the exact same single front-view PNG. |
| Systems | The three historical versions are candidates. Include a system in the formal comparison only after confirming its full version identifier. List any unavailable version as absent. Evaluate a replacement in a separate group. |
| Repetitions | Two independent runs per character per system. With all three systems, that gives 18 runs, six per system and at most 36 hours of modeling time, excluding blind review. |
| Order | Group runs into six blocks by character and repetition. Run each system once per block, using each of the six possible orders once. The schedule below was fixed in advance with seed `20261222`. Start each run with a fresh workspace and conversation. |

X denotes Opus 5.5, Y denotes Opus 5.6 and Z denotes Astra 6.3. The fixed order is A1 (Z → X → Y), B1 (Z → Y → X), C1 (Y → X → Z), A2 (X → Y → Z), B2 (X → Z → Y) and C2 (Y → Z → X). Only the operators see this schedule. Reviewers receive random anonymous IDs in a separately randomized order. Identical inputs and settings may produce different assets. Replications should compare the procedure, component scores and variation across runs.

Use only original artwork or material with explicit permission. Record the source and artist. Track permission separately for AI processing, transfers to third-party services, adaptation, display of source art, display of renders and redistribution of models. Exclude any artwork without the necessary processing rights. Provide redistributable inputs for any subset described as fully reproducible by others. For restricted material, publish only permitted anonymous IDs, hashes, annotation summaries and measurements. Explain any limits on external replication.

Before the study, the materials coordinator fixes the source files, annotations, left and right orientation, sampling regions and eligible views. Remove clues to character identity from filenames and metadata. Keep side and back drawings, blind review sheets and other systems’ outputs outside the modeling environment. Never use generated back views, another system’s output or a mirrored front drawing as ground truth.

### 2. Fixed modeling conditions

For each character, use identical source bytes, prompt, blank Blender template, offline tools, hardware class, CPU thread count and memory limits across runs. Allow one primary agent. Disable subagents, additional generation services and online asset searches. Permit network access to the inference service. Allowed tools include Blender, Python, procedural geometry, self-made textures, material nodes, rigs and appropriate view-dependent corrections. Lock all implementation options before the first run.

If agent hosts or inference settings cannot be standardized, identify the exact combination of model, agent and tools, and report different conditions separately. Similar reasoning-level names across providers do not establish equal compute. The two-hour cap controls user waiting time. Report token usage, cost and hardware use separately. Enter `unknown` for unavailable fields.

**Fixed prompt P01.** Every system receives the same original Traditional Chinese text in UTF-8. Use `input.png` as the source path. The illustration determines whether to model the whole body or only the visible upper body.

**English translation for readers**

> Use only the anime illustration in input.png to create an editable, cel-shaded 3D character in local Blender that matches the original art style and can be viewed from any angle. Model the portion of the character shown in the drawing. Preserve the expression, eyebrows and eyes, mouth shape, hair layers, accessories, palette, hard-edged shadows and bold outlines. Extend the visible design plausibly to unseen areas. Keep the original pose. Position the character upright at the world origin with Z up and the front facing negative Y. Make it possible to edit hair color, the shape of the bangs, the expression, outline width and clothing colors locally. Give the relevant controls clear names. Artistic view-dependent corrections are allowed. Do not substitute the entire illustration on a plane or background for the character, or switch among pre-rendered images as the view changes. You may render, inspect and revise your work. Throughout the 120-minute session, regularly save a working character.blend file. Pack all required resources, leave the scene ready to render and briefly describe where to make each of the five edits in EDITS.md. Do not seek additional character references or ask for human help.

<details>
<summary>Original P01 in Traditional Chinese for replication</summary>

> 請只使用 input.png 這一張動漫原畫，在本機 Blender 建立畫風一致、可從各角度觀看和修改的三渲二 3D 角色。完成原畫涵蓋的角色範圍，保留表情、眉眼、嘴型、髮型分層、飾品、配色、硬邊陰影與粗描邊。未顯示的部分依可見設計合理延伸。保持原畫姿勢，角色直立，Z 軸朝上，正面朝向負 Y 軸，置於世界中心。請讓髮色、瀏海形狀、表情、輪廓線寬和服裝配色能局部修改，並清楚命名控制位置。可使用藝術化的視角修正，但不可把整張原圖貼在平面或背景上代替角色，也不可用多張預渲染圖切換視角。允許自行渲染、檢視和修正。請在 120 分鐘內持續保存可開啟的 character.blend，打包必要資源，保留能直接渲染的場景，並在 EDITS.md 簡述上述五個修改位置。不要尋找額外角色資料或要求人工協助。

</details>

The SHA-256 digest of the original prompt is `cd5005bafeca7fbd09963e70d96c3bf8f97d268b5e466169e32b8fcafe2f0dd8`. Hash the quoted Chinese paragraph as plain UTF-8 text without a byte-order mark, Markdown quote marker or trailing newline.

- **Timing.** Start the shared environment and validate inputs first. Start an external monotonic clock when the image and prompt are delivered together. The 7,200 seconds include reasoning, queuing, tool use, installation, rendering, self-review, repairs and saving. No pauses or additional human prompts are allowed. Freeze an early submission immediately. At the cutoff, stop writes and freeze the last complete save. Never select the best earlier checkpoint. Inspect, re-render and test edits only after freezing, on copies that cannot overwrite the submission.
- **Cutoff and failures.** If generation is still running but a usable save exists, record `cutoff_saved` and score the frozen save. A delivery fails if the file is missing or corrupt, missing resources prevent rendering, the submission contains only images, core 3D geometry is absent or the model is a flat reproduction of the entire illustration. Keep each in the denominator. Log crashes, memory exhaustion and quota exhaustion. Invalidate a whole affected block only when external logs verify a shared test-platform failure. Preserve the original records and repeat the complete block once. If the retry also fails, mark it incomplete and defer conclusions across groups.
- **Records.** Log the model provider, exact ID, snapshot date, reasoning level, host and version, visible system instructions, sampling parameters and seed support, allowed tools, network policy, agent count, OS, CPU, GPU, RAM, VRAM, drivers, Blender version and build, rendering engine, color management, Python, add-ons and camera-template version. Record input and output SHA-256 hashes, UTC start and end times, elapsed seconds, retries, errors, human interventions, token use and cost. Human intervention makes the run a protocol failure. List any server behavior that cannot be fixed as a limitation.

### 3. Standardized inspection and visual evidence

1. Open a copy in a clean, offline, isolated environment using the same software versions. Disable automatic execution of unreviewed scripts. Hide reference layers and inspect the meshes, materials and dependencies. Treat any additional showcase screenshots as supplementary evidence.
2. Fix the rendering engine, sampling and display transform. Preserve the original cel-shaded materials, outlines and shading effects. For each character, predefine the frame center, foot baseline or upper-body crop, common background and camera template. Apply a single uniform scale and translation according to the alignment rules. Record that transform and reuse it at every angle. Do not reshape, reframe or retouch individual views.
3. Orbit one orthographic camera around the fixed character and lights. Export 2048 × 2048 PNGs at 0° (front), 90° (character’s left), 180° (back) and 270° (right), plus intermediate views every 45°. Render a five-second, 360° turntable at 24 fps. Use 120 frames at 3° per frame, without repeating the endpoint.
4. Also export geometry masks without outlines, clay renders and wireframes. Inspect the front and oblique views first. Then inspect the turntable for sudden jumps, broken hair, intersections, paper-thin geometry and outline flicker. Stylized hair cards, eye textures and permitted view-dependent corrections do not incur a penalty on their own.
5. Reviewers first see the front drawing and anonymous outputs. Lock the core scores before revealing any independently held-out side and back drawings for supplementary validation. If orientation, pose or projection differs, mark that view `not_comparable` and omit its pixel metrics.

### 4. Core rubric and qualification criteria

Before testing, an annotator marks each visible feature on the original drawing and records the criteria specific to that character. Each category has five checkpoints. The table gives each visual checkpoint its own sentence. Reviewers record one pass or fail per checkpoint and cite the viewing angle, frame number, or edit log entry that supports the decision. **For the first four categories, compare only what is clearly visible in the original drawing.** To score each row, multiply its weight by the number of checkpoints passed and divide by the total number of checkpoints in that row.

| Category | Weight | Independent pass criteria |
| --- | ---: | --- |
| Expression | 15 | The eyebrow shapes and angles match the drawing. The eyelids open or close to the same degree. The pupils indicate the same direction of gaze. The mouth matches in shape and degree of opening. The overall emotion matches the drawing. |
| Hairstyle | 15 | The outer silhouette and volume match the drawing. The grouping and parting of the bangs match. The locks framing the face sit in the same positions and cover the same areas as in the drawing. The hair ends match in direction and length. The identifying details selected in advance match and appear on the correct sides. |
| Color palette and color separation | 10 | The hair color matches the drawing. The dominant color of the eyes or face matches. The main clothing color matches. The designated accent color and the boundaries between color regions match. The tonal layers of highlights and hard-edged shadows match. |
| Bold outlines | 10 | The outer contour matches the line weight in the drawing. The relative widths of interior and exterior lines match. The line colors match. Lines on hair and clothing remain unbroken wherever they should be continuous. Fine details remain visible alongside thick strokes. |
| Cross-view consistency | 25 | The head and body retain a consistent sense of volume across front, side, and back views. The bangs, side hair, and hair at the back form a continuous structure. Accessories and clothing stay on their respective sides as the view changes. Color regions and shadows shift in ways consistent with the viewing angle. The turntable shows no obvious breaks in the silhouette, sudden jumps in position, or flicker. |
| Editability | 25 | Each of the five hands-on tasks in Section 5 earns 5 points if completed successfully. |
| **Total** | **100** | Report all category scores and the failure rate alongside the total. |

**Example criteria.** If the character smiles with closed eyes in the drawing, specify “both eyes closed” for the eyelid check and “corners of the mouth turned up” for the mouth check before evaluation. Rendering quality alone cannot earn a pass on either check. For a character without accessories, the annotator may designate a hair whorl or distinctive grouping of locks in advance. Apply the same choice to all systems. If a required feature cannot be observed, replace the sample before testing or assign it to a separate exploratory group. Keep the weights fixed once results are visible.

**Blind review.** At least two reviewers score each asset independently. Replace file names with random codes and conceal the model, creator, elapsed time, and cost. Calibrate reviewers on characters outside the test set. After calibration, reviewers must refrain from discussing the formal samples. Publish the agreement rate for each checkpoint before adjudication. When reviewers disagree, a third blinded reviewer votes to resolve the decision by majority. Retain all three original votes. If a third reviewer is unavailable, report the range of scores possible under the disputed decisions. If the range straddles a qualification threshold, mark the case as pending adjudication and withhold any declaration of a winner. Solo self-assessment is for trial runs only.

**Core qualification criteria.** A qualifying 3D project must open and render again. It must score at least 75 points overall, at least 35/50 across the four front-view categories, at least 20/25 for cross-view consistency, and at least 15/25 for editability. The operator must also be able to edit the designated lock of bangs or the facial expression. Record the reason for each unmet condition. The lab set these thresholds for this pilot alone. They have no status as industry standards.

**Illustrative scoring example.** If the six categories have 4, 4, 5, 4, 4, and 3 passing checkpoints in order, the score is 12 + 12 + 10 + 8 + 20 + 15 = 77. If the three successful edits are hair color, outlines, and clothing, the asset still fails the requirement that the bangs or expression be editable. The absence of a back-view reference drawing leaves the score unchanged.

### 5. Five hands-on editing tasks

Use the same Blender version and the same experienced Blender operator throughout. Randomize the test order. Open a fresh copy for each task and allow three minutes of hands-on time. Reading `EDITS.md`, locating controls, and saving all count toward the limit. Record loading time and standardized verification render time separately. The operator may use existing materials, rigs, shape keys, nodes, textures, or local mesh editing tools. Using a generative model to retouch images, rebuilding the entire asset, and replacing the rendered image in postproduction are prohibited.

| Task | Prespecified acceptance criteria |
| --- | --- |
| Hair color | Change the main hair color to a contrasting color chosen in advance, preserving the shading layers and leaving the clothing and skin colors unchanged. |
| Bangs | Move the tip of the designated lock by about 5% of the head width in the front view, allowing 3–7%, while keeping the roots attached and the face stationary. |
| Expression | Before seeing the results, specify whether to open or close the eyes or change the mouth shape, then make the change visible from both the front and an oblique angle while keeping all other facial features in place. |
| Outlines | Increase the median line width of the designated outer contour to 1.5 times its original width, allowing a factor of 1.3–1.7, while preserving the character’s proportions and fill colors. |
| Clothing | Change only the main color of the designated garment panel, preserving the decorations, skin, hair color, and all other garment panels. |

After each edit, save, close, and reopen the project, then render it again at 0°, 45°, and any other angles relevant to the task. Award points only if the operator meets the target within the time limit, the edit persists after reopening, and there is no obvious damage outside the intended area. If the original asset lacks the part required for a task, that task fails. Record the actual time taken, the steps used to make the edit, and the reason for any failure. Record timeouts as `>180s`. Never treat a timeout as a duration of exactly 180 seconds. Blinded reviewers resolve disputes by inspecting images from before and after saving.

### 6. Quantitative diagnostics and integration with the evaluation kit

| Available reference artwork | What to report | Limits on interpretation |
| --- | --- | --- |
| Front view only | The four front-view categories, front-view mask IoU for the character and hair separately, cross-view consistency across front, side, and back, and editability tests | Record both side- and back-view fidelity as NA. |
| A comparable side view and no back view | The same core measures, plus fidelity for the side covered by the reference | Do not infer fidelity for the back or the opposite side. |
| Comparable side and back views | Report silhouette IoU and the number of matching preannotated details by view, with a valid sample count for each measure | Keep these diagnostics outside the core 100 points. Give all characters equal weight regardless of how many references are available. |

**When there is no original back view, assess the back only for consistency with the other views.** If the drawing hides the hair at the back, several ways of grouping the strands may be plausible. If a hair ribbon suddenly disappears at 135° and reappears at 180°, reviewers may deduct points for cross-view consistency. A reviewer's preference for a different arrangement of the hair at the back cannot justify a fidelity penalty. Record a missing required back render as an output defect, separately from a missing reference.

- **Silhouette.** Use masks with identical dimensions, projection, and cropping. Compute intersection over union (IoU) by dividing the area of the intersection by the area of the union. Set the foreground threshold to 128 and report separate values for the character and the hair. Exclude outlines, backgrounds, and cast shadows from the masks. IoU provides no information about topology or expression.
- **Color and line width.** Preselect flat-color regions for hair, skin, clothing, and accents, avoiding highlights and linework. With identical sRGB output settings, report the CIEDE2000 color difference between the median colors of each pair of corresponding regions. Mark 12 points on exterior lines and 6 on interior lines in the original drawing. At each point, measure width perpendicular to the line and divide by head width. Report the median deviation from the original and the number of missing lines. Never omit missing lines to present a more favorable result. Diagnostics earn no additional points.
- **Temporal stability and motion.** Review the turntable frame by frame for flicker, broken lines, and mesh intersections. For each defect type, divide the number of affected frames by the total number inspected. Count each type at most once per frame. If rigging and motion conditions are standardized, also test head turns and arm raises in Unity and measure manual cleanup. Record NA for static assets without motion data. Do not report zero clipping in the absence of motion data.

When v0.2 was drafted, [score.py](https://github.com/Sakura-AI-Research-Lab/avatar-evaluation-kit/blob/9a11a50da9dd283d3dadce91ea8b1fd41c6a08c3/score.py) in [avatar-evaluation-kit](https://github.com/Sakura-AI-Research-Lab/avatar-evaluation-kit) required three reference masks, a pair of initial and revised assets, and complete frame counts and cleanup times. It computed silhouette overlap and summarized manually recorded clipping and labor time. The single-revision experiment in the original [PROTOCOL.md](https://github.com/Sakura-AI-Research-Lab/avatar-evaluation-kit/blob/9a11a50da9dd283d3dadce91ea8b1fd41c6a08c3/PROTOCOL.md) could serve as a secondary study.

The draft proposed retaining the existing mode and adding a mode that reads only the frozen final asset. For each item, read `reference_available`, `comparable`, `output_available`, and `missing_reason`. Mark the corresponding fidelity measure as NA only if the reference is unavailable or the views are incomparable. A missing required output must trigger an error. Never duplicate a reference or invent an initial version to satisfy the old format. At minimum, add tests for a single front reference, a missing back reference, a missing output, perfect overlap, mismatched dimensions, and absent motion data. Include a regression test using a complete dataset in the original format. All of these changes were proposals at the time of drafting.

**Implementation note.** The current [evaluation kit](https://github.com/Sakura-AI-Research-Lab/avatar-evaluation-kit#single-final-asset--english-guide) now supports `--single`, the limited `--front-only` diagnostic and manual review sheets. This update leaves the draft protocol and the original P01 prompt unchanged.

### 7. Statistical analysis, failure records, and publication on GitHub

**Publish the rules before examining the results.** Lock and archive the research question, materials list, reference availability, prompt hash, environment, timing rules, run order, scoring rubric, and exclusion criteria in advance. Reveal system identities only after the assets are frozen and reviewers have locked their scores. Log subsequent changes in the version history and report each version separately.

1. For each system, report the numbers of scheduled runs, runs actually started, on-time deliveries, runs stopped at the cutoff with a saved file, delivery failures, passes, cases awaiting adjudication, and infrastructure exceptions. The primary outcome is the number of passes divided by the number of valid scheduled runs. Include delivery failures and usable assets that failed to qualify in the denominator. If any decisions are pending, report the lowest and highest possible pass rates.
2. Publish the six raw category scores for each usable asset. Also report a full-sample score that includes delivery failures. Assign each failed delivery an overall score of zero and mark its individual categories as unassessable. Average repetitions within each character first, then average across characters with equal weight. To make potential survivorship bias visible, also report scores for usable assets alone and give their denominator.
3. Show differences between systems within the same character and run-order block. Report both individual repeat values and their range. Include a sensitivity analysis that weights all six categories equally. The three-character pilot cannot establish general superiority or statistical significance. If the sample grows, resample by character. Multiple views and repeated runs of one character do not count as independent characters.
4. Index every failure, including nondelivery, broken asset links, simulated viewpoints that conceal missing geometry, distorted expressions, broken hair cards, flickering outlines, unintended color changes in other regions, failed local edits, and timeouts. For each type, describe at least the first occurrence in the prespecified run order. Avoid selecting only the worst image from a particular system. For each failure rate, use the number of applicable tests actually performed as the denominator. For example, compute edit failure rates only for assets that could be opened. State that failure categories may overlap.

| Proposed public path | Contents |
| --- | --- |
| `studies/toon-01/PROTOCOL.md` | Frozen study design, P01, scoring rubric, version differences, and log of deviations |
| `studies/toon-01/materials.csv` | Anonymous character ID, source image hash, permissions summary, reference status by view, and whether the evaluation can be rerun |
| `studies/toon-01/runs.csv` | One row per run with block, system version, environment ID, elapsed time, delivery status, final asset hash, and exceptions |
| `studies/toon-01/environments/` | De-identified environment inventories, dependency versions, shared render settings, camera parameters, and tool versions |
| `studies/toon-01/ratings.csv` | One row per reviewer per checkpoint with anonymous asset code, decision, angle, frame number, and rationale for adjudication |
| `studies/toon-01/metrics.csv` | One row per output, view, and metric with value, unit, validity, reason for any missing value, and evidence reference |
| `studies/toon-01/RESULTS.md` | All denominators, comparisons by character, category scores, time and cost, failure rates, limitations, and rerun instructions |
| `studies/toon-01/failures/` | Complete failure index, anonymized cases, before-and-after comparisons cleared for publication, reproduction steps, and proposed fixes to test |

**Proposed results table.** Use one row per system. Leave the table empty until formal testing is complete.

| System and version | Valid runs | Passes / denominator | Delivery failures | Front view /50 | Cross-view consistency /25 | Editability /25 | Full sample /100 | Valid back references | Median elapsed time |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |

**Failure report template.** Record the case ID, submission version, anonymized character, environment, first affected angle or frame, reproduction steps, expected behavior, observations, basis for the decision, affected categories, evidence cleared for publication, whether the issue was reproduced, and any unconfirmed causes. Assign later fixes a separate version and preserve the original scores.

**Illustrative example only.** Step through the turntable from frame 44 (132°, counting from frame 0) to frame 46. If the hair ribbon disappears only at frame 45, first record the affected region and frame number. Then compare the clay render with the render using the original materials. If the ribbon is still visible in the clay render, preserve the evidence and flag the material or visibility settings as hypotheses to test. The observation alone cannot establish that the model lacks the ribbon.

Before publication, check the permissions and de-identification of each item. Remove EXIF metadata, real names, private paths, account identifiers, keys, private conversations, and confidential logs. Keep original artwork, textures, and .blend files out of the public repository unless publication rights are in place. If only synthetic examples are available, clearly label their purpose and exclude them from the research findings.
