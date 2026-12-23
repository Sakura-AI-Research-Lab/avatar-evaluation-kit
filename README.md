# Sakura AI Research Lab · Avatar comparison kit

Measure how an editable 3D character changes after one revision. Each run compares three silhouettes with artist references and summarizes separately recorded animation defects and editing effort. The included data are geometric test fixtures. No model or artist has been evaluated with them.

[Research website](https://sakura-ai-research-lab.heapedmusic6.chatgpt.site/) · [Pilot protocol](PROTOCOL.md) · [Run log](RUN_LOG.md) · [Ready-to-run ZIP](Sakura_Avatar_Kit.zip)

## 繁體中文快速開始

需要 Python 3.9 或更新版本。如果直接下載這個 GitHub 倉庫，先執行一次 `py make_demo.py demo` 產生範例（macOS 與 Linux 請使用 `python3`）。若使用附帶的 Sakura_Avatar_Kit.zip，解壓縮後進入 pilotkit 資料夾即可，不需再產生範例。Windows 輸入 `py score.py demo`，macOS 或 Linux 輸入 `python3 score.py demo`。範例使用合成圖形與假設的觀察紀錄，只用來測試工具。使用 PGM 遮罩時可完全離線執行。

1. 複製 `measurements-template.csv` 至新的實驗資料夾，重新命名為 `measurements.csv`。每個角色保留 `first` 初版與 `revised` 修正版各一列。填入總幀數、穿模幀數、人工修整分鐘數。每幀最多計一次穿模。
2. 依下方表格建立三組遮罩。正面、側面和背面需各有一張。使用固定鏡位、比例與姿勢。輸入模型時只給正面參考圖，側面和背面留到評估時才使用。
3. 使用 PNG 前先執行 `py -m pip install -r requirements.txt`。PNG 可用透明背景或黑底白色剪影。使用 PGM 可略過安裝。
4. 假設資料夾名稱為 `run01`，執行 `py score.py run01 -o summary.csv`。macOS 或 Linux 請把 `py` 換成 `python3`。結果檔名必須是新的。

每個角度的 IoU 越接近 1，輪廓重疊程度越高。穿模比例及修整時間越低越好。變化量等於修正版減初版，穿模比例的差值以百分點計。這個工具計算輪廓重疊，穿模與工時由實驗者記錄。

## Run the offline demo

For a fresh checkout, first run `python3 make_demo.py demo` once to build the synthetic masks. Skip that step if you unpacked the ready-to-run ZIP and opened the pilotkit folder. Use Python 3.9 or later. On Windows, replace `python3` with `py`.

```sh
python3 score.py demo
python3 score.py demo -o demo-summary.csv
python3 -m unittest -v
```

The supplied masks use binary PGM, so the demo needs only the Python standard library. PNG support is optional. Run `python3 -m pip install -r requirements.txt` to add Pillow. The PNG test skips when Pillow is absent. To regenerate identical inputs in a fresh directory, run `python3 make_demo.py demo-copy`. Both the generator and CSV writer refuse to overwrite existing destinations.

A useful check is the front view. The synthetic revision moves the head one pixel, so its front IoU falls even though its profile improves. The fictional clipping count goes from 10 to 4 in 100 frames. Its change should read −6.00 percentage points. The example demonstrates why each view remains separate.

## Prepare a study folder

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

## Collect comparable observations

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

## Interpret the output

```sh
python3 score.py run01 -o summary.csv
```

The CSV contains one row per character and metric. `change` equals revised minus first, calculated before rounding. A higher silhouette intersection over union (IoU) indicates closer alignment. IoU equals the number of foreground pixels shared by both masks divided by the number present in either mask. It ranges from 0 to 1. Lower clipping rates and fewer cleanup minutes are preferable. Rates are percentages, and rate changes are percentage points.

A good silhouette can hide poor topology, weak skinning or inaccurate textures. Review the turntable and the animation together with these scores. Keep a record of the reference license, model settings, prompt, revision instructions, Blender and Unity versions, camera setup, clip, reviewer and acceptance criteria with each run. Keep source art private unless you have permission to share it.
