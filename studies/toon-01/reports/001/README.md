# Research 001 · 一張原畫，三份 Blender 模型

**One drawing, three Blender models** · Sakura AI Research Lab · 2026-12-22 · Character 668

[繁體中文網頁版](https://sakura-ai-research-lab.github.io/reports/001/) · [Read in English](https://sakura-ai-research-lab.github.io/reports/001/#en) · [中文 PDF](Sakura_Research_001_ZH.pdf) · [English PDF](Sakura_Research_001_EN.pdf) · [BibTeX](citation.bib)

正面輪廓越接近原畫，局部修改時也越能保留細節嗎？我們檢查了同一張原畫的三份歷史成品。三視圖採用相同的取景規則，保留各自的站姿。正面 IoU 另用原畫近照的取景，排除外描邊。側、背面沒有參考圖，只觀察造型連貫性。

We compared three archived Blender projects made from one drawing. The nine full-body views share a framing rule, with each model in its stored stance. Front IoU uses separate masks in the original close-up, excluding outer ink. The side and back have no reference drawings and no fidelity scores.

| 模型 · Asset | 角色 IoU · Figure | 頭髮 IoU · Hair | 重開後修改仍在 · Edits retained |
|---|---:|---:|---:|
| Opus 5.5 | 78.51% | 67.11% | 5/5 |
| Opus 5.6 | 98.24% | 94.76% | 5/5 |
| Astra 6.3 · Ink | 96.42% | 91.88% | 5/5 |

## 修改時發生了什麼？ · What changed during editing?

- **Opus 5.5** 的中央瀏海只涉及一片網格。胸前改色時，領口兩條線是否屬於目標衣片仍待複核。The fringe edit involved one mesh. The two lines that changed color near the collar need review.
- **Opus 5.6** 的正面重疊率最高，但縮嘴時唇線被截平，上衣改色也波及裙褶。The closest front silhouette still showed a clipped lip line and unintended pleat recoloring during edits.
- **Astra 6.3 · Ink** 可用既有的 Pout 控制閉嘴，移動瀏海則牽涉六個網格。Its built-in Pout control closed the mouth. Moving the fringe involved six meshes.

## 核對數據 · Check the measurements

| 檔案 · File | 內容 · Contents |
|---|---|
| [views.csv](views.csv) | 九張全身圖的像素邊界與尺寸，含描邊。Nine full-body bounds including ink, using alpha ≥ 128. |
| [front-iou.csv](front-iou.csv) | 六組遮罩計數。Divide `intersection_px` by `union_px` and multiply by 100. The alternate annotation changes the result by at most 0.49 percentage points. |
| [edits.csv](edits.csv) | 15 次腳本修改、存檔與重開驗證。Methods and observations in randomized order. Blank cells indicate task-specific fields. `NA` means no formal rating or human timing. |

`Opus55`, `Opus56` and `Astra63_Ink` denote the three rows above. For example, 636,644 shared pixels divided by 648,047 union pixels gives 98.24% for the Opus 5.6 figure. The masks received AI-assisted annotations and await human review.

這是單一角色回顧，兩套遮罩標註仍待人工複核。沒有真人限時操作或獨立盲評，保存成功不等於取得滿分。結果無法代表三套系統的整體能力。[研究方案](../../PROTOCOL.md)中的試跑與正式測試另行執行。

This case is separate from the planned [TOON-01 study](../../PROTOCOL.en.md). No timed human edits or independent blind reviews took place. Persistence alone does not earn editing points. The results cannot rank the systems overall.

The illustration, character and renders retain their respective rights. The kit's MIT license does not grant rights to those works. Blender projects are excluded. 原畫、角色和渲染圖的權利歸各自權利人所有，未隨工具以 MIT 授權，亦未提供模型原檔。
