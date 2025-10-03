# 快速入門指南

本指南將引導您在 5 分鐘內完成群益 API 的環境設定和登入測試。

## 🚀 快速開始（5 分鐘）

### 步驟 1: 檢查系統需求 (30 秒)

```bash
# 檢查 Python 版本（需要 3.8+）
python --version

# 檢查 Python 位元版本
python -c "import platform; print(platform.architecture()[0])"
```

記住您的位元版本（64-bit 或 32-bit），稍後需要使用。

---

### 步驟 2: 註冊 DLL 檔案 (1 分鐘)

**重要：這是最關鍵的步驟！**

DLL 檔案需要在 Windows 系統中註冊才能使用。

#### 方法 1：使用註冊腳本（推薦）

1. **右鍵點擊** `register_dll.bat`
2. 選擇 **「以系統管理員身分執行」**
3. 等待註冊完成

```
✓ SKCOM.dll 註冊成功
✓ SKProxyLIB.dll 註冊成功
✓ SKWebCALib.dll 註冊成功
```

#### 方法 2：手動註冊

```bash
# 以系統管理員身分開啟 cmd
cd capital\libs
regsvr32 SKCOM.dll
regsvr32 SKProxyLIB.dll
regsvr32 SKWebCALib.dll
```

**注意：** 如果 DLL 檔案不存在，請先複製：
```bash
# 64-bit Python
xcopy /E /I ..\CapitalAPI_2.13.57_PythonExample\CapitalAPI_2.13.57_PythonExample\SKDLLPythonTester\libs libs

# 32-bit Python
xcopy /E /I ..\CapitalAPI_2.13.57_PythonExample\CapitalAPI_2.13.57_PythonExample\元件\x86 libs
```

---

### 步驟 3: 啟動虛擬環境 (30 秒)

```bash
# 啟動虛擬環境
venv\Scripts\activate

# 看到 (venv) 前綴表示成功
```

---

### 步驟 4: 安裝套件 (1 分鐘)

```bash
# 安裝所需套件
pip install -r requirements.txt
```

---

### 步驟 5: 測試 DLL 載入 (30 秒)

```bash
# 執行測試腳本
python test_dll.py
```

**預期結果：**
```
[測試 1] Python 環境檢查
✓ ...

[測試 2] DLL 檔案檢查
✓ SKCOM.dll: xxx bytes
✓ ...

[測試 3] 相依套件檢查
✓ comtypes: 已安裝
✓ ...

[測試 4] COM 元件載入測試
✓ COM 元件載入成功

[測試 5] SKCOMLib 模組檢查
✓ SKCOMLib 模組已生成

[測試 6] API 物件建立測試
✓ SKCenterLib 物件建立成功
✓ SKOrderLib 物件建立成功
✓ SKReplyLib 物件建立成功

✓ 所有測試通過！
```

如果看到錯誤，請參考 [錯誤排除](#錯誤排除)。

---

### 步驟 6: 設定帳號密碼 (1 分鐘)

```bash
# 編輯 .env 檔案
notepad .env
```

填入您的帳號密碼：
```env
CAPITAL_USER_ID=your_user_id
CAPITAL_PASSWORD=your_password
CAPITAL_ENVIRONMENT=2
```

**注意：**
- 測試帳號使用 `CAPITAL_ENVIRONMENT=2`
- 正式帳號使用 `CAPITAL_ENVIRONMENT=0`

---

### 步驟 7: 執行登入測試 (30 秒)

```bash
# 執行主程式
python main.py
```

**預期結果：**
```
========================================================
群益 API 登入系統
========================================================

API 版本: xxx

設定連線環境: 測試環境

正在登入: your_user_id
✓ 登入成功

初始化下單元件...
✓ 成功

取得帳戶資料...
✓ 成功

讀取憑證...
✓ 成功

連接回報主機...
✓ 成功

========================================================
系統初始化完成
========================================================
```

---

## ✅ 成功！

恭喜！您已成功設定群益 API 環境。

### 下一步

1. **閱讀 API 文件**
   - [API 函式使用說明](docs/introduction.md)

2. **開發您的交易策略**
   ```python
   from capital.login import CapitalLogin

   login = CapitalLogin()
   login.set_authority(2)  # 測試環境
   login.login(user_id, password)
   # ... 您的交易邏輯
   ```

3. **參考範例程式**
   - 登入模組：`src/capital/login.py`
   - 主程式：`main.py`
   - 測試程式：`tests/test_login.py`

---

## ❌ 錯誤排除

### 錯誤 1: 載入 COM 元件失敗

**錯誤訊息：**
```
載入 COM 元件失敗: [WinError -2147312566]
```

**解決方法：**

1. **確認 DLL 檔案存在**
   ```bash
   ls libs/SKCOM.dll
   ```

2. **檢查位元版本匹配**
   - Python 64-bit → 使用 x64 DLL
   - Python 32-bit → 使用 x86 DLL

3. **安裝 Visual C++ Redistributable**
   - 下載：https://aka.ms/vs/17/release/vc_redist.x64.exe
   - 安裝後重新啟動電腦

4. **重新執行測試**
   ```bash
   python test_dll.py
   ```

---

### 錯誤 2: 找不到 comtypes.gen.SKCOMLib

**解決方法：**

```bash
# 清除 comtypes 快取
rmdir /S /Q "%LOCALAPPDATA%\comtypes\gen"

# 重新執行測試
python test_dll.py
```

---

### 錯誤 3: 登入失敗

**可能原因：**

1. **帳號密碼錯誤**
   - 檢查 `.env` 檔案
   - 確認沒有多餘的空格

2. **環境設定錯誤**
   - 測試帳號用 `CAPITAL_ENVIRONMENT=2`
   - 正式帳號用 `CAPITAL_ENVIRONMENT=0`

3. **網路連線問題**
   - 檢查防火牆設定
   - 確認網路連線正常

---

### 更多問題？

查看詳細的錯誤排除指南：
- [完整錯誤排除文件](docs/troubleshooting.md)
- [README.md](README.md)

---

## 📚 學習資源

### 文件
- [API 函式使用說明](docs/introduction.md) - 12 個主要函式的詳細說明
- [錯誤排除指南](docs/troubleshooting.md) - 常見問題與解決方案
- [專案 README](README.md) - 完整的專案說明

### 程式碼範例
- `src/capital/login.py` - 登入模組原始碼
- `main.py` - 主程式範例
- `test_dll.py` - DLL 測試工具

### 官方文件
- 策略王COM元件使用說明_V2.13.57.docx
- 群益 API 官方網站

---

## 💡 小技巧

### 1. 啟用詳細日誌

編輯 `src/capital/login.py`：
```python
logging.basicConfig(
    level=logging.DEBUG,  # 改為 DEBUG
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
```

### 2. 使用互動式測試

```python
# 啟動 Python 互動模式
python

# 測試登入
from capital.login import CapitalLogin
login = CapitalLogin()
login.set_authority(2)
# ... 繼續測試
```

### 3. 自動化測試

```bash
# 執行所有測試
python -m pytest tests/
```

---

祝您使用愉快！ 🎉
