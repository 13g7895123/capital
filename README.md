# Capital API - 群益證券 Python API 整合專案

群益證券 API (SKCOM) 的 Python 整合專案，提供完整的登入、下單、報價功能。

## 📁 專案結構

```
capital/
├── src/                    # 原始碼
│   └── capital/           # 主要套件
│       ├── __init__.py
│       └── login.py       # 登入模組
│
├── docs/                   # 📚 文件目錄
│   ├── README.md          # 專案說明
│   ├── QUICKSTART.md      # 快速開始指南
│   ├── ERRORS_QUICKREF.md # 錯誤快速參考
│   ├── SOLUTION.md        # 問題解決方案
│   │
│   ├── introduction.md    # API 函式介紹
│   ├── requests.md        # API 需求說明
│   │
│   ├── login_error_analysis.md      # 登入錯誤分析
│   ├── login_warning_fix.md         # 登入警告修正
│   ├── announcement_registration.md # 註冊公告說明
│   ├── production_vs_test_env.md    # 環境比較
│   │
│   ├── error_602_analysis.md        # 錯誤 602 分析
│   ├── error_602_summary.md         # 錯誤 602 總結
│   ├── fix_602_step_by_step.md      # 錯誤 602 解決步驟
│   │
│   ├── troubleshooting.md           # 完整錯誤排除
│   ├── path_fix.md                  # 路徑問題修正
│   └── prompts.md                   # 開發記錄
│
├── tests/                  # 🧪 測試目錄
│   ├── test_dll.py        # DLL 載入測試
│   ├── test_login_debug.py # 登入診斷工具
│   ├── test_announcement.py # 公告註冊測試
│   └── diagnose_602.py    # 錯誤 602 診斷工具
│
├── scripts/                # 🔧 工具腳本
│   ├── register_dll.bat   # 註冊 DLL
│   ├── unregister_dll.bat # 反註冊 DLL
│   └── setup.bat          # 快速安裝
│
├── examples/               # 📝 範例程式
│   └── main.py            # 基本使用範例
│
├── config/                 # ⚙️ 設定檔案
│   └── .env.example       # 環境變數範例
│
├── libs/                   # 📦 DLL 檔案
│   ├── SKCOM.dll
│   └── ...                # 其他 DLL
│
├── venv/                   # Python 虛擬環境
├── .env                    # 環境變數（不納入版控）
├── .gitignore             # Git 忽略清單
└── requirements.txt        # Python 相依套件
```

## 🚀 快速開始

### 1. 環境設定

```bash
# 啟動虛擬環境
venv\Scripts\activate

# 安裝相依套件
pip install -r requirements.txt
```

### 2. 設定環境變數

複製 `config/.env.example` 到根目錄並重新命名為 `.env`：

```ini
CAPITAL_USER_ID=你的帳號
CAPITAL_PASSWORD=你的密碼
CAPITAL_ENVIRONMENT=0  # 0=正式環境, 2=測試環境
```

### 3. 註冊 DLL

以系統管理員身分執行：

```bash
scripts\register_dll.bat
```

### 4. 執行範例

```bash
python examples\main.py
```

## 📚 文件導覽

### 新手入門
- [快速開始](docs/QUICKSTART.md) - 5分鐘快速上手
- [錯誤快速參考](docs/ERRORS_QUICKREF.md) - 常見錯誤速查

### API 使用
- [API 函式介紹](docs/introduction.md) - 12個 API 函式說明
- [環境設定](docs/production_vs_test_env.md) - 正式/測試環境比較

### 問題排除
- [完整錯誤排除](docs/troubleshooting.md) - 詳細排除步驟
- [登入錯誤分析](docs/login_error_analysis.md) - 登入問題診斷
- [錯誤 602 解決](docs/fix_602_step_by_step.md) - 憑證問題完整解決

### 進階主題
- [註冊公告說明](docs/announcement_registration.md) - 登入前必要步驟
- [路徑問題修正](docs/path_fix.md) - DLL 路徑設定

## 🧪 測試工具

### DLL 診斷
```bash
python tests\test_dll.py
```

### 登入診斷
```bash
python tests\test_login_debug.py
```

### 憑證檢查
```bash
python tests\check_certificate.py
```

### 錯誤 602 診斷
```bash
python tests\diagnose_602.py
```

### 公告註冊測試
```bash
python tests\test_announcement.py
```

## 🔧 工具腳本

### 註冊 DLL（需要管理員權限）
```bash
scripts\register_dll.bat
```

### 反註冊 DLL
```bash
scripts\unregister_dll.bat
```

### 快速安裝
```bash
scripts\setup.bat
```

## 📝 使用範例

### 基本登入

```python
from src.capital.login import CapitalLogin
from dotenv import load_dotenv
import os

# 載入環境變數
load_dotenv()

# 建立登入物件
login = CapitalLogin()

# 設定環境（0=正式, 2=測試）
login.set_authority(int(os.getenv('CAPITAL_ENVIRONMENT', 0)))

# 登入
user_id = os.getenv('CAPITAL_USER_ID')
password = os.getenv('CAPITAL_PASSWORD')
nCode, msg = login.login(user_id, password)

if nCode == 0:
    print("登入成功！")
else:
    print(f"登入失敗: {msg}")
```

更多範例請參考 `examples/` 目錄。

## ⚠️ 常見問題

### Q1: 登入失敗 602 錯誤？
**A:** 這是憑證問題，請參考 [錯誤 602 解決步驟](docs/fix_602_step_by_step.md)

### Q2: DLL 載入失敗？
**A:** 請執行 `python tests\test_dll.py` 診斷，參考 [SOLUTION.md](docs/SOLUTION.md)

### Q3: 如何切換環境？
**A:** 修改 `.env` 中的 `CAPITAL_ENVIRONMENT`，詳見 [環境說明](docs/production_vs_test_env.md)

### Q4: 測試帳號如何申請？
**A:** 聯繫群益客服 (02) 2700-8899 申請測試帳號

## 📞 聯繫支援

**群益客服**
- 電話：(02) 2700-8899
- 服務時間：週一至週五 08:30-17:00
- 網站：https://www.capital.com.tw/

## 📄 授權

本專案使用群益證券提供的 API，請遵守相關使用條款。

## 🔖 版本資訊

- **API 版本**: 2.13.57
- **專案版本**: 1.0.0
- **最後更新**: 2025-10-03

## 🗂️ 目錄說明

| 目錄 | 說明 | 重要檔案 |
|------|------|----------|
| **src/** | 原始碼 | `login.py` - 登入模組 |
| **docs/** | 文件 | 所有 `.md` 說明文件 |
| **tests/** | 測試工具 | 診斷和測試腳本 |
| **scripts/** | 工具腳本 | DLL 註冊、安裝腳本 |
| **examples/** | 範例程式 | 使用範例 |
| **config/** | 設定檔 | `.env.example` 範本 |
| **libs/** | DLL 檔案 | 群益 API 元件 |

## 📋 檢查清單

使用前確認：

- [ ] Python 已安裝（3.8+）
- [ ] 虛擬環境已啟動
- [ ] 相依套件已安裝（`pip install -r requirements.txt`）
- [ ] DLL 已註冊（`scripts\register_dll.bat`）
- [ ] `.env` 檔案已設定
- [ ] 憑證已安裝（Windows 憑證儲存區）
- [ ] 測試工具通過（`python tests\test_dll.py`）

---

**開始使用**: [快速開始指南](docs/QUICKSTART.md)
