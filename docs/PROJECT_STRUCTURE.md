# Capital API 專案架構說明

## 📋 目錄

1. [整體架構](#整體架構)
2. [目錄說明](#目錄說明)
3. [核心模組](#核心模組)
4. [文件組織](#文件組織)
5. [測試架構](#測試架構)
6. [設定管理](#設定管理)
7. [擴充指南](#擴充指南)

---

## 整體架構

```
capital/
│
├── 📦 核心模組 (src/)
│   └── capital/
│       ├── __init__.py          # 套件初始化
│       └── login.py             # 登入核心模組
│
├── 📚 文件系統 (docs/)
│   ├── 入門文件/               # README, QUICKSTART
│   ├── API 文件/               # introduction, requests
│   ├── 錯誤排除/               # troubleshooting, error_*
│   └── 進階主題/               # announcement, environment
│
├── 🧪 測試系統 (tests/)
│   ├── 環境測試                # test_dll
│   ├── 功能測試                # test_login, test_announcement
│   └── 診斷工具                # diagnose_602
│
├── 🔧 工具腳本 (scripts/)
│   ├── DLL 管理                # register_dll, unregister_dll
│   └── 環境設定                # setup
│
├── 📝 範例程式 (examples/)
│   └── 使用範例                # main.py
│
├── ⚙️ 設定檔案 (config/)
│   └── 環境變數範本            # .env.example
│
├── 📦 外部元件 (libs/)
│   └── 群益 DLL               # SKCOM.dll, ...
│
└── 🐍 Python 環境 (venv/)
    └── 虛擬環境                # 隔離的 Python 環境
```

---

## 目錄說明

### 1. `src/` - 原始碼目錄

**用途：** 存放所有 Python 原始碼

**結構：**
```
src/
└── capital/              # 主要套件
    ├── __init__.py      # 套件初始化
    │   - 版本資訊
    │   - 套件匯出
    │
    └── login.py         # 登入模組
        - CapitalLogin 類別
        - 事件處理器
        - API 封裝
```

**設計原則：**
- 遵循 Python 套件標準結構
- 便於 `pip install -e .` 安裝
- 支援模組化擴充

**未來擴充：**
```
src/capital/
├── __init__.py
├── login.py           # 登入模組
├── quote.py           # 報價模組（待實作）
├── order.py           # 下單模組（待實作）
├── reply.py           # 回報模組（待實作）
└── utils.py           # 工具函式（待實作）
```

### 2. `docs/` - 文件目錄

**用途：** 統一存放所有 Markdown 文件

**分類組織：**

#### A. 入門文件
```
docs/
├── README.md          # 專案說明（主要）
├── QUICKSTART.md      # 快速開始（5分鐘入門）
└── PROJECT_STRUCTURE.md # 本文件
```

#### B. API 文件
```
docs/
├── introduction.md    # API 函式介紹（12個函式）
├── requests.md        # API 需求說明
└── SOLUTION.md        # DLL 問題解決方案
```

#### C. 錯誤排除文件
```
docs/
├── ERRORS_QUICKREF.md          # 快速參考卡
├── troubleshooting.md          # 完整排除指南
├── login_error_analysis.md     # 登入錯誤分析
├── login_warning_fix.md        # 登入警告修正
├── error_602_analysis.md       # 錯誤 602 完整分析
├── error_602_summary.md        # 錯誤 602 快速總結
├── fix_602_step_by_step.md    # 錯誤 602 解決步驟
└── path_fix.md                # 路徑問題修正
```

#### D. 進階主題文件
```
docs/
├── announcement_registration.md # 註冊公告說明
├── production_vs_test_env.md   # 環境比較
└── prompts.md                  # 開發記錄（內部）
```

**文件索引：**

| 文件 | 用途 | 讀者 |
|------|------|------|
| README.md | 專案總覽 | 所有人 |
| QUICKSTART.md | 快速入門 | 新手 |
| ERRORS_QUICKREF.md | 錯誤速查 | 遇到問題時 |
| introduction.md | API 學習 | 開發者 |
| troubleshooting.md | 深入排錯 | 進階使用者 |

### 3. `tests/` - 測試目錄

**用途：** 存放所有測試和診斷工具

**檔案說明：**

#### A. 環境測試
```python
# test_dll.py
# 用途：測試 DLL 載入和 API 物件建立
# 使用：python tests/test_dll.py
# 測試項目：
#   - Python 環境檢查
#   - DLL 檔案存在性
#   - COM 元件載入
#   - API 物件建立
```

#### B. 功能測試
```python
# test_login_debug.py
# 用途：登入功能完整診斷
# 使用：python tests/test_login_debug.py
# 測試步驟：
#   1. 檢查環境變數
#   2. 建立登入物件
#   3. 檢查 API 版本
#   4. 設定連線環境
#   5. 執行登入
#   6. 初始化其他元件

# test_announcement.py
# 用途：測試公告註冊功能
# 使用：python tests/test_announcement.py
# 驗證：OnReplyMessage 事件是否正確註冊
```

#### C. 診斷工具
```python
# diagnose_602.py
# 用途：錯誤 602 專用診斷工具
# 使用：python tests/diagnose_602.py
# 診斷：
#   - 憑證安裝狀態
#   - 憑證有效期限
#   - 憑證與帳號匹配
#   - 提供解決建議
```

**測試流程：**
```
1. test_dll.py         → 確認環境正確
   ↓
2. test_login_debug.py → 診斷登入問題
   ↓
3. diagnose_602.py     → 針對憑證問題（如需要）
   ↓
4. test_announcement.py → 驗證公告註冊（進階）
```

### 4. `scripts/` - 工具腳本目錄

**用途：** 存放自動化腳本和工具

**檔案說明：**

```batch
# register_dll.bat
# 用途：註冊群益 COM 元件
# 使用：以系統管理員身分執行
# 功能：
#   - 註冊 SKCOM.dll
#   - 註冊 SKProxyLIB.dll
#   - 註冊 SKWebCALib.dll

# unregister_dll.bat
# 用途：反註冊 COM 元件
# 使用：以系統管理員身分執行
# 情境：重新安裝或清理

# setup.bat
# 用途：一鍵環境設定
# 功能：
#   - 建立虛擬環境
#   - 安裝相依套件
#   - 註冊 DLL
#   - 建立 .env 範本
```

**使用順序：**
```
1. setup.bat           → 首次安裝
2. register_dll.bat    → 註冊 DLL（setup 會自動執行）
3. unregister_dll.bat  → 清理時使用（選用）
```

### 5. `examples/` - 範例程式目錄

**用途：** 提供使用範例和教學程式

**當前檔案：**

```python
# main.py
# 用途：基本使用範例
# 功能：
#   - 環境變數載入
#   - 登入流程
#   - 基本 API 使用
```

**未來擴充：**
```
examples/
├── main.py                  # 基本登入範例
├── quote_example.py        # 報價範例（待實作）
├── order_example.py        # 下單範例（待實作）
├── reply_example.py        # 回報範例（待實作）
└── advanced/               # 進階範例
    ├── strategy.py         # 策略範例
    └── async_example.py    # 非同步範例
```

### 6. `config/` - 設定檔案目錄

**用途：** 存放設定檔案和範本

**檔案說明：**

```ini
# .env.example
# 用途：環境變數範本
# 使用：複製到根目錄並重新命名為 .env

CAPITAL_USER_ID=你的帳號
CAPITAL_PASSWORD=你的密碼
CAPITAL_ENVIRONMENT=0  # 0=正式, 2=測試
```

**未來擴充：**
```
config/
├── .env.example        # 環境變數範本
├── config.yaml         # 進階設定（待實作）
├── logging.yaml        # 日誌設定（待實作）
└── strategies/         # 策略設定（待實作）
    └── example.yaml
```

### 7. `libs/` - DLL 檔案目錄

**用途：** 存放群益 COM 元件

**必要檔案：**
```
libs/
├── SKCOM.dll           # 主要 COM 元件
├── SKProxyLIB.dll      # 代理元件
├── SKWebCALib.dll      # 憑證元件
├── SKTradeLib.dll      # 交易元件
├── CTSecuritiesATL.dll
├── SecuCompx64.dll     # 64位元系統
└── libsolclient_64.dll # 64位元系統
```

**來源：**
```
從 CapitalAPI_2.13.57_PythonExample/元件/x64/ 或 x86/
複製到本專案的 libs/ 目錄
```

### 8. `venv/` - 虛擬環境目錄

**用途：** Python 虛擬環境

**建立：**
```bash
python -m venv venv
```

**啟動：**
```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

**不納入版控：**
- 已加入 `.gitignore`
- 每個開發者獨立建立

---

## 核心模組

### CapitalLogin 類別

**位置：** `src/capital/login.py`

**主要功能：**

```python
class CapitalLogin:
    """群益 API 登入類別"""

    def __init__(self, dll_path=None):
        """初始化登入物件"""

    def set_authority(self, authority_flag=0):
        """設定連線環境
        Args:
            authority_flag: 0=正式, 1=正式SGX, 2=測試, 3=測試SGX
        """

    def login(self, user_id, password):
        """登入群益 API"""

    def initialize_order(self):
        """初始化下單元件"""

    def get_user_account(self):
        """取得使用者帳號"""

    def read_cert(self):
        """讀取憑證"""

    def connect_reply(self):
        """連接回報主機"""

    def get_api_version(self):
        """取得 API 版本"""
```

**事件處理器：**

```python
class SKReplyLibEvent:
    """ReplyLib 事件處理器"""

    def OnReplyMessage(self, bstrUserID, bstrMessages):
        """公告訊息事件（登入必要）"""
        return -1  # 必須回傳 -1

    def OnComplete(self, bstrUserID):
        """回報完成事件"""

    # ... 其他事件

class SKOrderLibEvent:
    """OrderLib 事件處理器"""

    def OnAccount(self, bstrLogInID, bstrAccountData):
        """帳號資訊事件"""

    def OnAsyncOrder(self, nStampID, nCode, bstrMessage):
        """非同步委託事件"""

    # ... 其他事件
```

**執行流程：**

```
1. __init__()
   → 載入 DLL
   → 生成 COM 類型庫

2. set_authority()
   → 建立 API 物件
   → 註冊事件處理器 ⭐
   → 設定連線環境

3. login()
   → SKCenterLib_Login()
   → 登入成功

4. initialize_order()
   → 初始化下單元件

5. get_user_account()
   → 取得帳號清單

6. read_cert()
   → 讀取憑證（下單前必要）

7. connect_reply()
   → 連接回報主機
```

---

## 文件組織

### 文件層級

```
第一層：入門文件
├── README.md          ← 從這裡開始
└── QUICKSTART.md      ← 5分鐘入門

第二層：問題解決
├── ERRORS_QUICKREF.md ← 遇到錯誤先看這裡
└── troubleshooting.md ← 深入排錯

第三層：深入學習
├── introduction.md    ← 學習 API
└── announcement_registration.md ← 理解機制

第四層：專項文件
├── error_602_*.md     ← 特定問題
└── production_vs_test_env.md ← 特定主題
```

### 文件關聯

```
README.md
  ├→ QUICKSTART.md
  │   └→ ERRORS_QUICKREF.md
  │       └→ troubleshooting.md
  │           ├→ error_602_analysis.md
  │           ├→ login_error_analysis.md
  │           └→ path_fix.md
  │
  └→ introduction.md
      └→ announcement_registration.md
          └→ production_vs_test_env.md
```

### 閱讀路徑

**新手路徑：**
```
README → QUICKSTART → ERRORS_QUICKREF → 開始使用
```

**問題排除路徑：**
```
遇到錯誤 → ERRORS_QUICKREF → troubleshooting → 特定錯誤文件
```

**深入學習路徑：**
```
introduction → announcement_registration → production_vs_test_env
```

---

## 測試架構

### 測試分類

#### 1. 環境測試（Environment Tests）
- **test_dll.py** - DLL 載入測試
- 檢查項目：Python 環境、DLL 檔案、COM 元件

#### 2. 功能測試（Functional Tests）
- **test_login_debug.py** - 登入功能測試
- **test_announcement.py** - 公告註冊測試
- 驗證項目：登入流程、事件註冊

#### 3. 診斷工具（Diagnostic Tools）
- **diagnose_602.py** - 錯誤 602 診斷
- 診斷項目：憑證狀態、帳號匹配

### 測試流程圖

```
開始
  ↓
test_dll.py
  ├─ 成功 → test_login_debug.py
  │           ├─ 成功 → 完成 ✓
  │           └─ 失敗 →
  │                ├─ 602 → diagnose_602.py
  │                └─ 2017 → test_announcement.py
  └─ 失敗 → 檢查 DLL 安裝
```

---

## 設定管理

### 環境變數

**位置：** `.env`（根目錄）

```ini
# 帳號設定
CAPITAL_USER_ID=你的帳號
CAPITAL_PASSWORD=你的密碼

# 環境設定
CAPITAL_ENVIRONMENT=0  # 0=正式, 2=測試

# 日誌設定（未來）
LOG_LEVEL=INFO
LOG_FILE=capital.log

# API 設定（未來）
API_TIMEOUT=30
MAX_RETRIES=3
```

### 設定優先順序

```
1. 環境變數（.env）      ← 最高優先權
2. 設定檔（config.yaml）  ← 中等優先權（未來）
3. 程式預設值            ← 最低優先權
```

---

## 擴充指南

### 新增模組

**步驟：**

1. 在 `src/capital/` 建立新模組
2. 實作功能
3. 在 `src/capital/__init__.py` 匯出
4. 在 `examples/` 新增範例
5. 在 `tests/` 新增測試
6. 在 `docs/` 更新文件

**範例：新增報價模組**

```python
# 1. 建立 src/capital/quote.py
class CapitalQuote:
    def __init__(self, login):
        self.login = login
        # ...

    def subscribe(self, stock_no):
        """訂閱報價"""
        # ...

# 2. 更新 src/capital/__init__.py
from .login import CapitalLogin
from .quote import CapitalQuote  # 新增

# 3. 建立 examples/quote_example.py
from src.capital import CapitalLogin, CapitalQuote

login = CapitalLogin()
# ... 登入

quote = CapitalQuote(login)
quote.subscribe("2330")

# 4. 建立 tests/test_quote.py
def test_quote_subscribe():
    # ...

# 5. 更新 docs/introduction.md
# 新增報價功能說明
```

### 新增文件

**分類規則：**

- 入門教學 → 根目錄或 `docs/`
- API 說明 → `docs/introduction.md` 或獨立檔案
- 錯誤排除 → `docs/troubleshooting.md` 或 `error_*.md`
- 專題說明 → `docs/` 獨立檔案

**命名規則：**

- 小寫加底線：`error_602_analysis.md`
- 大寫用於重要文件：`README.md`, `QUICKSTART.md`
- 描述性命名：`fix_602_step_by_step.md`

### 新增測試

**測試類型：**

```python
# 單元測試 - tests/unit/
def test_login_authority():
    login = CapitalLogin()
    nCode, msg = login.set_authority(0)
    assert nCode == 0

# 整合測試 - tests/integration/
def test_full_login_flow():
    login = CapitalLogin()
    login.set_authority(0)
    nCode, msg = login.login(user_id, password)
    assert nCode == 0

# 診斷工具 - tests/
def diagnose_issue():
    # 互動式診斷工具
    # ...
```

---

## 版本控制

### Git 忽略清單

```gitignore
# Python
__pycache__/
*.py[cod]
venv/

# 環境設定
.env

# IDE
.vscode/
.idea/
*.swp

# 系統檔案
.DS_Store
Thumbs.db

# API 元件（太大）
libs/*.dll
```

### 版本標記

- 主版本：重大更新（1.0.0 → 2.0.0）
- 次版本：新功能（1.0.0 → 1.1.0）
- 修訂版：錯誤修正（1.0.0 → 1.0.1）

---

## 總結

### 架構特色

✅ **模組化** - 功能獨立，易於擴充
✅ **文件完整** - 涵蓋入門到進階
✅ **測試齊全** - 環境、功能、診斷測試
✅ **易於維護** - 清晰的目錄結構
✅ **使用簡單** - 豐富的範例和工具

### 維護建議

1. **文件先行** - 新功能先寫文件
2. **測試驅動** - 新功能先寫測試
3. **範例豐富** - 提供實用範例
4. **保持更新** - 定期更新文件

### 後續規劃

- [ ] 報價功能模組
- [ ] 下單功能模組
- [ ] 回報功能模組
- [ ] 策略範例
- [ ] Web API 介面
- [ ] Docker 容器化

---

**版本：** 1.0.0
**最後更新：** 2025-10-03
