# TOON-01 試跑 · Trial run

一個角色、三套 AI、各跑一次，最多 6 小時建模時間。目的是確認流程跑得通，並得到「三套裡有幾套過關」這個初步數字。

**這是試跑，不列入正式結果。** 自己評自己跑的成品不算盲評。這個角色之後也不能放進正式測試。規則以[完整研究方案](../PROTOCOL.md)為準。

## 開始之前

1. 選一張你擁有權利的正面全身原畫，存成 `input.png`。
2. 複製三份 [`review-template.csv`](../../../review-template.csv)，命名為 `votes-T1.csv`、`votes-T2.csv`、`votes-T3.csv`。
3. 先寫下這個角色每個檢查點的判準，例如「雙眼閉合」。看到成品之後就不再改。

## 跑三次

照 [`runs.csv`](runs.csv) 的順序，一次跑一套。

1. 開全新的工作區和對話，不要沿用舊的。
2. 同時交出 `input.png` 和 [`P01.txt`](P01.txt) 的全文，一個字都不要改。從這一刻開始計時 2 小時。
3. 中途不暫停、不補提示。提早交件就提早結束。
4. 時間到就停。留下最後一份能打開的 `character.blend`，複製一份備份，之後不再改原檔。
5. 把模型版本、起訖時間和狀況填進 `runs.csv`。沒交出檔案也要填，它仍然算一次。

`delivery_state` 請填 `delivered`（準時交件）、`cutoff_saved`（時間到但有存檔）或 `failed`（沒有可用檔案）。

## 評分

1. 每件成品用同一個正交相機，每 45° 算一張圖，再做一圈 120 幀的轉台。
2. 請別人把三件成品的檔名打亂再給你，評分時盡量不知道是誰做的。
3. 每個修改任務都從乾淨的副本開始，限 3 分鐘：髮色、瀏海、表情、描邊、服裝。
4. 填完 30 個檢查點，每個都附證據，然後執行下面的指令。macOS 和 Linux 請把 `py` 換成 `python3`。

```
py review.py votes-T1.csv
```

檔案能打開、能重新算圖，而且 `Unmet rubric conditions = none`，這套就算過關。把總分和沒過的條件填回 `runs.csv`。

## 可以怎麼說

可以說「在一個角色的試跑中，三套系統有 N 套達到我們的門檻，由一人評分」。不能說哪一套比較強，因為只有一個角色、各跑一次。

---

## English summary

One character, three AI systems, one run each, at most six hours of modeling. The trial checks that the procedure works and gives a first count of how many systems reach the pass mark.

**This is a trial and stays out of the formal results.** Scoring your own runs is not a blind review, and the trial character cannot be used in the formal study. The [full protocol](../PROTOCOL.en.md) takes precedence.

- Use a front-view, full-body drawing you hold the rights to, saved as `input.png`. Write down the criteria for each checkpoint before you see any output.
- Follow the order in [`runs.csv`](runs.csv). Start each run in a fresh workspace and conversation. Deliver `input.png` with the exact text of [`P01.txt`](P01.txt), then allow two hours with no pauses and no extra prompts.
- Freeze the last working `character.blend`. Record every run, including failures, as `delivered`, `cutoff_saved` or `failed`.
- Render each model every 45° with one orthographic camera, plus a 120-frame turntable. Ask someone else to shuffle the file names before you score.
- Give each of the five edits three minutes on a fresh copy. Fill in [`review-template.en.csv`](../../../review-template.en.csv) and run `python3 review.py votes-T1.csv`.
- A run passes if the file opens and renders again and the script prints `Unmet rubric conditions = none`.

You can report “in a one-character trial scored by one person, N of 3 systems reached our pass mark”. You cannot claim that one system is better than another.

`P01.txt` has the SHA-256 digest `cd5005bafeca7fbd09963e70d96c3bf8f97d268b5e466169e32b8fcafe2f0dd8`.
