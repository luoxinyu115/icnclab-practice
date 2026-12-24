# ICNCLAB 練習 repo

ICNCLAB 實驗室新手村用來練習 Git 與 PR 的地方。改壞了也沒關係，重點是把流程走熟。

> **這是公開的 repo，任何人都看得到，刪掉的內容也會留在歷史裡。**
> 不要寫本名、學號、信箱、電話，也不要放密碼、金鑰或未發表的研究內容。

## 你要做什麼

| 關卡 | 做法 | 要改的東西 |
|---|---|---|
| 0-3 送出第一個 PR | 先 Fork，再從自己的 Fork 送 PR | 在 `goals/` 新增一個自己的檔案 |
| 0-5 口頭報到 | 同上，當面做一次 | 在自己的 `goals/` 檔案多寫一行 |
| 1-1 走完一輪審查 | 取得寫入權限後，直接在這個 repo 開分支 | 修錯字、補說明，或在 `practice/` 加一個小函式 |

詳細步驟以新手村的任務單為準。送 PR 前先讀 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 資料夾

- `goals/`：學習目標，一人一個檔案
- `practice/`：練習用的小函式
- `tests/`：小函式的測試

## 執行測試與檢查

只有改 `practice/` 或 `tests/` 時才需要。在 repo 資料夾開 PowerShell，依序執行：

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install pytest ruff
.\.venv\Scripts\python.exe -m pytest
.\.venv\Scripts\python.exe -m ruff check .
```

pytest 要全部通過，ruff 要看到 `All checks passed!`。
