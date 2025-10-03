# 錯誤快速參考卡

快速診斷和解決群益 API 常見問題。

---

## 🔴 SK_ERROR_TELNET_LOGINSERVER_FAIL

**症狀：** 登入伺服器連線失敗

**最可能原因：**
1. ❌ 帳號或密碼錯誤
2. ❌ 環境設定錯誤（正式帳號用測試環境，或反之）
3. ❌ 沒有測試帳號但使用測試環境

**快速檢查：**
```bash
# 1. 檢查 .env
cat .env

# 2. 執行診斷
python test_login_debug.py
```

**常見解決方案：**
- 仔細檢查帳號密碼（密碼區分大小寫）
- 確認環境設定：正式帳號用 `0`，測試帳號用 `2`
- 改用正式環境：`CAPITAL_ENVIRONMENT=0`

📖 **詳細說明：** [docs/login_error_analysis.md](docs/login_error_analysis.md)

---

## 🟡 錯誤代碼 2017 / SK_WARNING_REGISTER_REPLYLIB_ONREPLYMESSAGE_FIRST

**症狀：** 警告需要先註冊事件處理器

**錯誤訊息：** SK_WARNING_REGISTER_REPLYLIB_ONREPLYMESSAGE_FIRST (2017)

**原因：** 登入前沒有註冊公告事件（OnReplyMessage）

**官方說明：** 請（註冊）接收公告再登入

**解決：** ✅ 本專案已自動處理

`CapitalLogin` 類別會在登入前自動註冊 `OnReplyMessage` 事件。
- 位置：`src/capital/login.py` → `_register_reply_events()` (第 141 行)
- 時機：`_create_objects()` 自動呼叫 (第 134 行)
- 回傳：OnReplyMessage 回傳 -1 (第 175 行)

如果仍看到此錯誤，請檢查：
1. 是否手動修改了 login.py
2. 是否跳過了正常的登入流程
3. 是否自行建立 SKCenter 物件但未註冊事件

📖 **詳細說明：**
- [docs/announcement_registration.md](docs/announcement_registration.md) - 註冊公告完整說明
- [docs/login_warning_fix.md](docs/login_warning_fix.md) - 登入警告修正

---

## 🔴 錯誤代碼 602

**症狀：** 登入失敗: 602

**原因：** 雙因子登入失敗（V2.13.35 以上版本實施雙因子認證）

**官方說明：** 代表憑證可能過期或未安裝憑證

**最可能原因：**
1. ❌ 憑證未安裝（50%）
2. ❌ 憑證已過期（30%）
3. ❌ 憑證與登入ID不匹配（15%）
4. ❌ 電腦存在多張憑證造成混淆（5%）

**快速診斷：**
```bash
# 1. 檢查憑證
certmgr.msc
# 展開「個人」→「憑證」→ 查找群益憑證

# 2. 測試憑證讀取
python -c "from capital.login import CapitalLogin; l=CapitalLogin(); l.set_authority(0); print(l.read_cert())"
```

**快速解決：**
```bash
# 前往群益金融網申請/更新憑證
# 1. 群益金融網 → 登入
# 2. 憑證專區 → AP軟體憑證
# 3. 立即申請/展延
# 4. 下載憑證精靈(RAWinApp)
# 5. 輸入身分證字號+密碼
# 6. 完成憑證申請與安裝
```

**相關錯誤代碼：**
- 600: 驗證憑證錯誤
- **602: 雙因子登入失敗（本錯誤）**
- 604: 憑證過期或已註銷

📖 **詳細說明：** [docs/error_602_analysis.md](docs/error_602_analysis.md)

---

## 🔴 WinError -2147312566

**症狀：** 載入 COM 元件失敗

**原因：** DLL 路徑問題

**快速解決：**
```bash
# 1. 檢查 DLL 是否存在
ls libs/SKCOM.dll

# 2. 註冊 DLL（以管理員身分）
右鍵 register_dll.bat → 以系統管理員身分執行

# 3. 測試
python test_dll.py
```

📖 **詳細說明：** [SOLUTION.md](SOLUTION.md)

---

## 🔴 WinError -2147221164

**症狀：** 類別未登錄

**原因：** COM 元件沒有在 Windows 註冊

**解決：**
```bash
# 以系統管理員身分執行
右鍵 register_dll.bat → 以系統管理員身分執行

# 或手動註冊
regsvr32 libs\SKCOM.dll
```

📖 **詳細說明：** [docs/troubleshooting.md](docs/troubleshooting.md)

---

## 🔴 FileNotFoundError

**症狀：** 找不到檔案 `C:\...\17_capital\libs`

**原因：** 路徑層級計算錯誤

**解決：** ✅ 已修正

`login.py` 已修正路徑計算邏輯。
正確路徑：`C:\...\17_capital\capital\libs`

📖 **詳細說明：** [docs/path_fix.md](docs/path_fix.md)

---

## 📋 診斷流程

### 1. 環境檢查
```bash
# DLL 載入測試
python test_dll.py
```

**預期結果：** ✓ 所有測試通過

### 2. 登入診斷
```bash
# 詳細登入診斷
python test_login_debug.py
```

**預期結果：** ✓ 登入成功

### 3. 完整測試
```bash
# 執行主程式
python main.py
```

---

## 🆘 如果問題持續

### 步驟 1：收集資訊
```bash
# Python 版本
python --version

# Python 位元版本
python -c "import platform; print(platform.architecture()[0])"

# API 版本
python -c "from src.capital.login import CapitalLogin; l=CapitalLogin(); print(l.get_api_version())"
```

### 步驟 2：查看詳細文件
- [完整錯誤排除指南](docs/troubleshooting.md)
- [登入錯誤分析](docs/login_error_analysis.md)
- [完整解決方案](SOLUTION.md)

### 步驟 3：聯繫協助
提供以下資訊：
- Python 版本和位元
- API 版本
- 完整錯誤訊息
- `.env` 設定（不要提供密碼）

---

## ✅ 檢查清單

使用登入前，確認：

- [ ] Python 已安裝（3.8+）
- [ ] 虛擬環境已啟動
- [ ] 相依套件已安裝（`pip install -r requirements.txt`）
- [ ] DLL 檔案在 `libs/` 目錄
- [ ] DLL 已註冊（`register_dll.bat`）
- [ ] `.env` 檔案已建立
- [ ] 帳號密碼已正確填入 `.env`
- [ ] 環境設定正確（測試=2，正式=0）
- [ ] 測試腳本通過（`test_dll.py`）

---

## 📚 完整文件索引

### 新手入門
- [README.md](README.md) - 專案說明
- [QUICKSTART.md](QUICKSTART.md) - 快速入門（5分鐘）

### API 使用
- [docs/introduction.md](docs/introduction.md) - 12 個 API 函式說明

### 問題排除
- [docs/troubleshooting.md](docs/troubleshooting.md) - 完整錯誤排除
- [docs/login_error_analysis.md](docs/login_error_analysis.md) - 登入錯誤分析
- [docs/login_warning_fix.md](docs/login_warning_fix.md) - 登入警告修正
- [docs/path_fix.md](docs/path_fix.md) - 路徑問題修正
- [SOLUTION.md](SOLUTION.md) - COM 元件問題解決方案

### 診斷工具
- `test_dll.py` - DLL 載入測試
- `test_login_debug.py` - 登入詳細診斷
- `main.py` - 主程式

### 管理工具
- `register_dll.bat` - 註冊 DLL
- `unregister_dll.bat` - 反註冊 DLL
- `setup.bat` - 快速安裝

---

**版本：** 2.13.57
**最後更新：** 2025-10-03
