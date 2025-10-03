# 群益 API Python 專案

使用群益 API 進行股票交易的 Python 專案

## 專案結構

```
capital/
├── src/
│   └── capital/
│       ├── __init__.py
│       └── login.py          # 登入模組
├── config/
│   └── config.yaml           # 設定檔
├── docs/
│   ├── introduction.md       # API 函式使用說明
│   ├── prompts.md
│   └── requests.md
├── tests/                    # 測試檔案
├── venv/                     # 虛擬環境
├── .env.example              # 環境變數範例
├── .gitignore
├── requirements.txt          # 相依套件
└── README.md
```

## 安裝說明

### 快速安裝（Windows）

執行安裝腳本：
```bash
setup.bat
```

### 手動安裝

#### 1. 建立虛擬環境

```bash
python -m venv venv
```

#### 2. 啟動虛擬環境

Windows:
```bash
venv\Scripts\activate
```

Linux/Mac:
```bash
source venv/bin/activate
```

#### 3. 安裝相依套件

```bash
pip install -r requirements.txt
```

#### 4. 複製 DLL 檔案（如果 libs 目錄不存在）

**注意：本專案已包含 DLL 檔案在 `libs/` 目錄，此步驟通常可跳過**

如果需要重新複製，根據您的 Python 位元版本選擇對應的 DLL：

檢查 Python 位元版本：
```bash
python -c "import platform; print(platform.architecture()[0])"
```

如果是 **64-bit**：
```bash
# Windows
xcopy /E /I ..\CapitalAPI_2.13.57_PythonExample\CapitalAPI_2.13.57_PythonExample\SKDLLPythonTester\libs libs

# Linux/Mac
cp -r ../CapitalAPI_2.13.57_PythonExample/CapitalAPI_2.13.57_PythonExample/SKDLLPythonTester/libs/* libs/
```

如果是 **32-bit**：
```bash
# 使用 x86 目錄的 DLL
xcopy /E /I ..\CapitalAPI_2.13.57_PythonExample\CapitalAPI_2.13.57_PythonExample\元件\x86 libs
```

#### 5. 註冊 DLL（重要！）

**以系統管理員身分執行：**

方法 1（推薦）：
- 右鍵點擊 `register_dll.bat`
- 選擇「以系統管理員身分執行」

方法 2：
```bash
# 以系統管理員身分開啟 cmd
cd capital\libs
regsvr32 SKCOM.dll
regsvr32 SKProxyLIB.dll
regsvr32 SKWebCALib.dll
```

#### 6. 測試 DLL 載入

```bash
python test_dll.py
```

如果看到「✓ 所有測試通過！」表示環境設定正確。

#### 6. 設定環境變數

複製 `.env.example` 為 `.env` 並填入實際的帳號密碼：

```bash
cp .env.example .env
```

編輯 `.env` 檔案：
```
CAPITAL_USER_ID=your_actual_user_id
CAPITAL_PASSWORD=your_actual_password
CAPITAL_ENVIRONMENT=2
```

## 使用方法

### 基本登入範例

```python
from capital.login import CapitalLogin

# 建立登入物件
login = CapitalLogin()

# 設定連線環境（0=正式, 2=測試）
login.set_authority(2)

# 登入
nCode, msg = login.login("user_id", "password")

if nCode == 0:
    print("登入成功！")

    # 初始化下單元件
    login.initialize_order()

    # 取得帳戶資料
    login.get_user_account()

    # 讀取憑證
    login.read_cert()

    # 連接回報主機
    login.connect_reply()

    # 取得 API 版本
    version = login.get_api_version()
    print(f"API 版本: {version}")
else:
    print(f"登入失敗: {msg}")
```

### 使用環境變數

```python
import os
from dotenv import load_dotenv
from capital.login import CapitalLogin

# 載入環境變數
load_dotenv()

login = CapitalLogin()
login.set_authority(int(os.getenv('CAPITAL_ENVIRONMENT', 2)))

user_id = os.getenv('CAPITAL_USER_ID')
password = os.getenv('CAPITAL_PASSWORD')

nCode, msg = login.login(user_id, password)
```

## API 函式說明

詳細的 API 函式使用說明請參考：[docs/introduction.md](docs/introduction.md)

## 注意事項

1. **安全性**：請勿將帳號密碼直接寫在程式碼中，使用環境變數或設定檔
2. **環境設定**：測試時請使用測試環境 (environment=2)
3. **憑證**：某些功能需要先安裝憑證才能使用
4. **DLL 路徑**：確保 SKCOM.dll 在正確的路徑下

## 開發指南

### 新增功能模組

在 `src/capital/` 目錄下新增模組檔案，例如：

```python
# src/capital/order.py
from .login import CapitalLogin

class OrderService:
    def __init__(self, login: CapitalLogin):
        self.login = login
        # ...
```

### 執行測試

```bash
pytest tests/
```

## 授權

本專案僅供學習與研究使用。

## 常見問題排除

### 錯誤：載入 COM 元件失敗 [WinError -2147312566]

**解決方案：**

1. **確認 DLL 檔案存在**
   ```bash
   # 檢查 libs 目錄
   ls libs/
   ```
   應該看到 SKCOM.dll 及其他相關 DLL

2. **執行測試腳本**
   ```bash
   python test_dll.py
   ```

3. **檢查 Python 位元版本**
   ```bash
   python -c "import platform; print(platform.architecture()[0])"
   ```
   確保使用對應版本的 DLL

4. **安裝 Visual C++ Redistributable**
   - 下載 [VC++ 2015-2022 (x64)](https://aka.ms/vs/17/release/vc_redist.x64.exe)

**詳細排除步驟請參考：** [docs/troubleshooting.md](docs/troubleshooting.md)

### 其他常見問題

- **找不到 comtypes.gen.SKCOMLib**
  - 清除快取：刪除 `%LOCALAPPDATA%\comtypes\gen` 目錄
  - 重新執行程式

- **登入失敗**
  - 確認帳號密碼正確
  - 檢查連線環境設定（測試帳號用環境 2）
  - 確認網路連線

## 參考文件

- [API 函式使用說明](docs/introduction.md)
- [錯誤排除指南](docs/troubleshooting.md)
- 策略王COM元件使用說明_V2.13.57.docx
- [群益 API 官方文件](https://www.capital.com.tw/)
