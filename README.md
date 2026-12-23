# Sakura AI Research Lab · Avatar evaluation kit

Evaluate a single frozen 3D character with one front drawing, or compare two versions after a revision. The kit measures silhouette overlap and can summarize a human review. The bundled demos are synthetic. The case study below uses archived Blender models.

[單張原畫研究方案 · TOON-01](studies/toon-01/PROTOCOL.md) · [人工盲評表](review-template.csv) · [實驗紀錄](RUN_LOG.md) · [原版雙版本方案](PROTOCOL.md) · [研究室網站](https://sakura-ai-research-lab.github.io/) · [下載含範例的 ZIP](https://github.com/Sakura-AI-Research-Lab/avatar-evaluation-kit/raw/refs/heads/main/Sakura_Avatar_Kit.zip)

[Full TOON-01 protocol in English](studies/toon-01/PROTOCOL.en.md) · [English review sheet](review-template.en.csv) · [English guide](#single-final-asset--english-guide) · [MIT License](LICENSE)

**TOON-01** compares three AI modeling workflows using the same front drawing, prompt and two-hour limit. The original first-versus-revised experiment is a separate secondary study.

## [Research 001 · 一張原畫，三份 Blender 模型](studies/toon-01/reports/001)

[繁體中文](https://sakura-ai-research-lab.github.io/reports/001/) · [English](https://sakura-ai-research-lab.github.io/reports/001/#en) · [PDFs and CSVs](studies/toon-01/reports/001)

角色 668 的三份歷史成品都能保存五項修改。Opus 5.6 的正面角色輪廓最接近原畫（IoU 98.24%），但縮嘴時唇線被截平，胸前改色也影響了裙褶。這項回顧研究不計入 TOON-01 正式測試。

All 15 scripted edits persisted. Opus 5.6 had the highest front silhouette IoU (98.24%), but its mouth and clothing edits affected the lower lip line and skirt pleats. This single-character retrospective is separate from the planned TOON-01 trial.

## 繁體中文快速開始

### 一張正面原畫，一份成品

需要 Python 3.9 以上。下載上方 ZIP，解壓後進入 `pilotkit` 資料夾。若從 GitHub 原始碼開始，請先執行一次 `py make_demo.py demo-single --single`。Windows 使用 `py`，macOS 和 Linux 改用 `python3`。

```sh
py score.py demo-single --single -o example.csv
```

範例用幾何圖形測試程式。正面 IoU 應顯示 `0.9379`，側面與背面應顯示 `NA (no_reference)`。此數字只用來確認工具運作。重跑時換一個 CSV 檔名，或省略 `-o example.csv` 只看終端輸出。

正式使用時，每份成品建立一個獨立資料夾，例如 `run01`。工具讀取預先對齊的輪廓遮罩，不會開啟 Blender、建立角色或自動去背。原畫請用自有或已授權的素材，渲染皆來自同一份凍結成品。

| 放在 run01 裡的檔案 | 內容 |
| --- | --- |
| `reference/front.png` | 正面原畫的角色遮罩，必填 |
| `reference/side.png`、`reference/back.png` | 有獨立側稿或背稿才放。不可用正面鏡像或成品代替 |
| `final/front.png`、`final/side.png`、`final/back.png` | 同一件成品的正面、角色左側、背面遮罩，三視角模式必填 |

- PNG 先執行 `py -m pip install -r requirements.txt`。透明 PNG 取 alpha，無透明度時使用黑底白色剪影。移除背景、投影與描邊。也可使用不需安裝套件的二進位 PGM。每個位置僅放一種格式。
- 相機投影、姿勢、比例及裁切須對齊。三張成品遮罩使用同一畫布尺寸。腳本不縮放圖片。執行 `py score.py run01 --single -o run01.csv`，不需初版、修正版、動作、工時或 `measurements.csv`。
- **只有一張正面成品圖**時，放好兩張正面遮罩後，執行 `py score.py run01 --single --front-only`。只輸出正面這一列，無法判斷轉身一致性或完整交付。完整模式缺任何應交的成品視角都會報錯。
- 有側稿但投影或姿勢不可比時，事先記錄理由，使用 `--not-comparable side`。缺稿時直接省略該參考檔。只在有可比原畫時算該視角的還原度。**沒有背稿時，只人工檢查背面與其他視角是否連貫。**
- 髮型輪廓可另建同格式資料夾，放入頭髮專用遮罩，執行 `py score.py hair01 --single --region hair`。若只有正面髮型遮罩，再加 `--front-only`。工具不會自動分割頭髮。
- 完整研究另需右側、斜角、轉台、可開啟的 3D 專案與實際編輯證據，詳見[研究方案](studies/toon-01/PROTOCOL.md)。輪廓重疊率不列入 100 分量表。沒有動作資料時，穿模率和修整時間均為 NA。

### 人工盲評與分數驗算

1. 每位評審為每件匿名作品複製一份 [review-template.csv](review-template.csv)。在 30 列填入相同的匿名 `asset_id` 和 `reviewer_id`，保留原本的檢查點。以 UTF-8 CSV 儲存。
2. 按方案逐項填入 `pass` 或 `fail`，在 `evidence` 填入可核對的角度、幀號或操作紀錄。補充理由寫在 `notes`。待評的 `decision` 留空。評審先鎖分，之後才揭示另外保留的側背原畫做額外驗證。
3. 執行 `py review.py votes.csv`。可驗算表情、髮型、配色、粗描邊、跨視角一致性及可編輯性。每類評完五項才有該類分數，未評完全部項目時總分為 NA。
4. 保留每位評審原始紀錄。分歧按方案另行裁決，將裁決結果存為一份新表再驗算。工具只計算單表分數及量表門檻，無法驗證證據、取代盲評裁決或判定 3D 專案能否開啟和重渲染。

## Single final asset · English guide

Python 3.9+ is sufficient for PGM. Install Pillow with `python3 -m pip install -r requirements.txt` for PNG. Replace `python3` with `py` on Windows. Skip the first command if you opened the `pilotkit` folder in the bundled ZIP.

```sh
python3 make_demo.py demo-single --single
python3 score.py demo-single --single
python3 score.py demo-single --single --front-only -o front.csv
python3 -m unittest -v
```

Use one folder per frozen asset. Supply an aligned mask at `reference/front.png` and three masks from that same asset under `final/` named `front.png`, `side.png` (character's left) and `back.png`. Use the same canvas throughout. Remove outlines, shadows and background props. Each mask may instead be a P5 `.pgm` file. Transparent PNGs use alpha. Opaque PNGs require white-on-black grayscale. Threshold is 128. No motion log or earlier version is needed. Submit only original or authorized inputs.

For held-out artist references, add `reference/side.png` and/or `reference/back.png` after blind review. The synthetic demo gives 0.9379 in front. Each missing reference yields NA. Review the continuity of shapes, colours and outlines manually across the rendered views and turntable. Never infer unseen details from a front drawing.

| CSV field | Meaning |
| --- | --- |
| `synthetic` | True when the input directory carries the demo marker `SYNTHETIC.txt`. Keep demo results out of research data. |
| `scope`, `region`, `view` | `three_views` or limited `front_only`, character or hair, and camera angle label. Use `--region hair` with separately prepared hair masks. |
| `reference_available`, `comparable` | A reference mask exists and is eligible for comparison, respectively. Record incompatible poses or projections before scoring. Repeat `--not-comparable side` or `--not-comparable back` for excluded views with existing masks. |
| `output_available` | Always true in successful reports. Missing required or invalid masks stop the command before a CSV is created. |
| `missing_reason`, `iou` | `no_reference` or `not_comparable` gives `NA`. A blank reason means a measured overlap from 0 to 1. A measured zero is retained. |

Use `--single --front-only` for a limited front-pair diagnostic. This omits all other views and cannot establish cross-view consistency. An asset with missing required outputs must still be recorded as incomplete in the study. Do not substitute the diagnostic for a failed submission.

For manual review, make a copy of [review-template.en.csv](review-template.en.csv) for each asset and reviewer. The Traditional Chinese [review-template.csv](review-template.csv) uses the same scoring rules. Keep the original template files beside `review.py`. Use one language per sheet and preserve all 30 criteria. Use the same anonymous IDs on every row. Record `pass` or `fail` and an evidence reference per check. Leave pending decisions blank. Save as UTF-8 and run `python3 review.py votes.csv`. Incomplete categories and totals stay NA. Resolve disagreements separately and verify the actual 3D project before any qualification decision. IoU is only a diagnostic.

## 原版雙版本比較 · Paired study

預設指令仍執行初版與修正版的比較。從原始碼開始時，先執行一次 `py make_demo.py demo`。若使用附帶範例的 ZIP，直接執行 `py score.py demo`。

1. 複製 `measurements-template.csv` 至新的實驗資料夾，重新命名為 `measurements.csv`。每個角色保留 `first` 初版與 `revised` 修正版各一列。填入總幀數、穿模幀數、人工修整分鐘數。每幀最多計一次穿模。
2. 依下方表格建立三組遮罩。正面、側面和背面需各有一張。使用固定鏡位、比例與姿勢。輸入模型時只給正面參考圖，側面和背面留到評估時才使用。
3. 使用 PNG 前先執行 `py -m pip install -r requirements.txt`。PNG 可用透明背景或黑底白色剪影。使用 PGM 可略過安裝。
4. 假設資料夾名稱為 `run01`，執行 `py score.py run01 -o summary.csv`。macOS 或 Linux 請把 `py` 換成 `python3`。結果檔名必須是新的。

每個角度的 IoU 越接近 1，輪廓重疊程度越高。穿模比例及修整時間越低越好。變化量等於修正版減初版，穿模比例的差值以百分點計。這個工具計算輪廓重疊，穿模與工時由實驗者記錄。

### Run the paired demo

For a fresh checkout, first run `python3 make_demo.py demo` once to build the synthetic masks. Skip that step if you unpacked the ready-to-run ZIP and opened the pilotkit folder. Use Python 3.9 or later. On Windows, replace `python3` with `py`.

```sh
python3 score.py demo
python3 score.py demo -o demo-summary.csv
python3 -m unittest -v
```

The supplied masks use binary PGM, so the demo needs only the Python standard library. PNG support is optional. Run `python3 -m pip install -r requirements.txt` to add Pillow. PNG tests skip when Pillow is absent. To regenerate identical inputs in a fresh directory, run `python3 make_demo.py demo-copy`. Both the generator and CSV writer refuse to overwrite existing destinations.

A useful check is the front view. The synthetic revision moves the head one pixel, so its front IoU falls even though its profile improves. The fictional clipping count goes from 10 to 4 in 100 frames. Its change should read −6.00 percentage points. The example demonstrates why each view remains separate.

### Prepare a paired study folder

Copy `measurements-template.csv` into a new folder named `run01` as `measurements.csv`. Supply the following files for each character. The ID in the CSV must exactly match its folder.

| Directory inside run01 | Required files | Source |
| --- | --- | --- |
| `avatar_01/reference/` | `front.pgm`, `side.pgm`, `back.pgm` | Artist silhouettes |
| `avatar_01/first/` | Same three names | Original Blender asset |
| `avatar_01/revised/` | Same three names | Asset after one revision |

Each view can use `.png` in place of `.pgm`. Supply exactly one file per view and version. Use lowercase extensions. Use character IDs that begin with an English letter or digit and contain only those characters, hyphens or underscores. For a second character, add a second folder and two more CSV rows.

- **PGM** uses a single binary P5 image with max value 255. Use white for the subject and black for the background.
- **PNG** uses the alpha channel if the image contains transparency. An opaque file must be grayscale with a white subject on black. Export 8-bit PNGs. Avoid shadows and background props.
- **Binarization** treats values of 128 or above as foreground. Every mask must have both foreground and background.

### Collect comparable observations

Choose original or licensed character references. Give the modeling system only the front view. Reserve the side and back drawings for scoring. Save the first mesh and one revision separately. Freeze the camera setup before rendering. Use a neutral pose, a fixed orthographic scale and object origin, the same profile direction and the same crop. Each view must have identical pixel dimensions across its three inputs. The scorer never rescales or aligns the images.

Replay the same Unity clip for both versions. Keep the rig settings, frame range, playback speed and cameras fixed. Before recording cleanup time, define the acceptance test and keep a fresh copy of each unedited version.

| CSV column | What to enter |
| --- | --- |
| `character` | Folder ID |
| `version` | One `first` row and one `revised` row per ID |
| `frames` | Positive integer number of frames reviewed, identical for both versions |
| `clipped_frames` | Number of frames with visible hair or clothing intersections, counted once per frame |
| `edit_minutes` | Hands-on minutes from opening that version to passing the same checks, excluding unattended compute time |

Record clipping and editing manually. Enter zero only for measured zeros. If a version never passes, document that failure separately and withhold its paired score. Report excluded pairs alongside any later findings.

### Interpret the paired output

```sh
python3 score.py run01 -o summary.csv
```

The CSV contains one row per character and metric. `change` equals revised minus first, calculated before rounding. A higher silhouette intersection over union (IoU) indicates closer alignment. IoU equals the number of foreground pixels shared by both masks divided by the number present in either mask. It ranges from 0 to 1. Lower clipping rates and fewer cleanup minutes are preferable. Rates are percentages, and rate changes are percentage points.

A good silhouette can hide poor topology, weak skinning or inaccurate textures. Review the turntable and the animation together with these scores. Keep a record of the reference license, model settings, prompt, revision instructions, Blender and Unity versions, camera setup, clip, reviewer and acceptance criteria with each run. Keep source art private unless you have permission to share it.


## License · 授權

The evaluation kit, its documentation, review templates and synthetic fixtures are available under the [MIT License](LICENSE). Keep the copyright and permission notices with copies or substantial portions. The license does not cover external artwork, submitted models, renders or third-party dependencies.

評測工具、使用文件、盲評表與合成測試資料採用 [MIT 授權](LICENSE)。散布副本或實質部分時，請保留版權與授權聲明。外部原畫、受測模型、渲染圖及第三方相依套件各有其授權範圍。
