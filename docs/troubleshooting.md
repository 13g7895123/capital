# 群益 API 錯誤排除指南

## 常見錯誤與解決方案

### 0. 類別未登錄：[WinError -2147221164]

**錯誤訊息：**
```
[WinError -2147221164] 類別未登錄
```

**原因：**
- COM 元件（DLL）尚未在 Windows 註冊表中註冊

**解決方案：**

#### 使用註冊腳本（推薦）
1. 右鍵點擊 `register_dll.bat`
2. 選擇「以系統管理員身分執行」
3. 等待註冊完成

#### 手動註冊
```bash
# 以系統管理員身分開啟 cmd
cd capital\libs
regsvr32 SKCOM.dll
regsvr32 SKProxyLIB.dll
regsvr32 SKWebCALib.dll
```

#### 驗證註冊成功
```bash
# 執行測試腳本
python test_dll.py

# 應該看到
✓ SKCenterLib 物件建立成功
✓ SKOrderLib 物件建立成功
✓ SKReplyLib 物件建立成功
```

---

### 1. 載入 COM 元件失敗：[WinError -2147312566]

**錯誤訊息：**
```
載入 COM 元件失敗: [WinError -2147312566] 載入類型程式庫/DLL 時發生錯誤。
```

**原因：**
- SKCOM.dll 檔案路徑不正確
- 缺少相依的 DLL 檔案
- DLL 檔案版本不相容

**解決方案：**

#### 方案 1：確認 DLL 檔案位置
確保所有 DLL 檔案都在 `capital/libs/` 目錄中：

```bash
capital/
└── libs/
    ├── SKCOM.dll                    # 主要 COM 元件
    ├── Interop.SKCOMLib.dll
    ├── SKProxyLIB.dll
    ├── SKTradeLib.dll
    ├── SKWebCALib.dll
    ├── CTSecuritiesATL.dll
    ├── SecuCompx64.dll             # 64位元系統需要
    └── libsolclient_64.dll         # 64位元系統需要
```

#### 方案 2：手動指定 DLL 路徑
```python
from capital.login import CapitalLogin

# 手動指定完整路徑
dll_path = r"C:\Jarvis\17_idea\17_capital\capital\libs\SKCOM.dll"
login = CapitalLogin(dll_path=dll_path)
```

#### 方案 3：檢查 Python 位元版本
確保 Python 版本與 DLL 位元相符：

```bash
# 檢查 Python 版本
python -c "import platform; print(platform.architecture())"

# 如果是 64-bit，使用 x64 目錄的 DLL
# 如果是 32-bit，使用 x86 目錄的 DLL
```

**複製正確版本的 DLL：**

64位元系統：
```bash
cp CapitalAPI_2.13.57_PythonExample/CapitalAPI_2.13.57_PythonExample/元件/x64/* capital/libs/
```

32位元系統：
```bash
cp CapitalAPI_2.13.57_PythonExample/CapitalAPI_2.13.57_PythonExample/元件/x86/* capital/libs/
```

---

### 1.5. FileNotFoundError: 系統找不到指定的檔案

**錯誤訊息：**
```
FileNotFoundError: [WinError 2] 系統找不到指定的檔案。: 'C:\\Jarvis\\17_idea\\17_capital\\libs'
```

**原因：**
- DLL 路徑層級計算錯誤
- 路徑少了一層 `capital` 目錄

**正確路徑應該是：**
```
C:\Jarvis\17_idea\17_capital\capital\libs\SKCOM.dll  ✓
```

**而不是：**
```
C:\Jarvis\17_idea\17_capital\libs\SKCOM.dll  ✗
```

**解決方案：**

#### 確認專案結構
```
C:\Jarvis\17_idea\17_capital\
└── capital/                    ← 專案根目錄
    ├── src/
    │   └── capital/
    │       └── login.py
    └── libs/                   ← DLL 應該在這裡
        └── SKCOM.dll
```

#### 驗證 DLL 位置
```bash
# 確認 DLL 檔案存在
ls C:\Jarvis\17_idea\17_capital\capital\libs\SKCOM.dll
```

#### 如果問題持續
```bash
# 執行測試腳本查看詳細路徑資訊
cd capital
python test_dll.py
```

測試腳本會顯示實際搜尋的路徑，幫助診斷問題。

**詳細說明：** 參考 [docs/path_fix.md](path_fix.md)

---

### 2. 找不到 comtypes.gen.SKCOMLib 模組

**錯誤訊息：**
```
ModuleNotFoundError: No module named 'comtypes.gen.SKCOMLib'
```

**原因：**
- 第一次使用 COM 元件時，comtypes 需要生成類型庫
- 生成過程失敗或未完成

**解決方案：**

#### 方案 1：清除並重新生成
```python
import shutil
from pathlib import Path

# 清除 comtypes 快取
comtypes_cache = Path.home() / "AppData" / "Local" / "comtypes" / "gen"
if comtypes_cache.exists():
    shutil.rmtree(comtypes_cache)

# 重新執行程式，讓 comtypes 重新生成
```

#### 方案 2：手動生成類型庫
```python
import comtypes.client

# 指定 DLL 路徑
dll_path = r"C:\Jarvis\17_idea\17_capital\capital\libs\SKCOM.dll"

# 生成類型庫
comtypes.client.GetModule(dll_path)
```

---

### 3. 登入警告：SK_WARNING_REGISTER_REPLYLIB_ONREPLYMESSAGE_FIRST

**警告訊息：**
```
登入失敗: SK_WARNING_REGISTER_REPLYLIB_ONREPLYMESSAGE_FIRST
```

**原因：**
- 在登入前沒有註冊 ReplyLib 的事件處理器
- 這是必須的初始化步驟

**解決方案：**

群益 API 要求在登入前必須先註冊事件處理器。本專案的 `login.py` 已自動處理此問題。

如果仍然出現此警告，請確認：

#### 檢查事件處理器是否正確註冊

```python
from capital.login import CapitalLogin

# CapitalLogin 會自動註冊事件處理器
login = CapitalLogin()  # 內部會自動呼叫 _register_reply_events()
```

#### 手動註冊事件處理器（如需要）

```python
import comtypes.client

# 建立事件處理類別
class SKReplyLibEvent:
    def OnReplyMessage(self, bstrUserID, bstrMessages):
        print(f"OnReplyMessage: {bstrUserID} - {bstrMessages}")
        return -1  # 必須回傳確認碼

    def OnComplete(self, bstrUserID):
        print(f"OnComplete: {bstrUserID}")

# 註冊事件處理器（登入前）
SKReplyEvent = SKReplyLibEvent()
SKReplyLibEventHandler = comtypes.client.GetEvents(m_pSKReply, SKReplyEvent)

# 現在可以登入了
m_pSKCenter.SKCenterLib_Login(user_id, password)
```

**詳細說明：** 參考 [docs/login_warning_fix.md](login_warning_fix.md)

---

### 4. 登入伺服器連線失敗：SK_ERROR_TELNET_LOGINSERVER_FAIL

**錯誤訊息：**
```
ERROR - 登入失敗: SK_ERROR_TELNET_LOGINSERVER_FAIL
```

**說明：**
- 這表示無法連接到群益登入伺服器
- 事件處理器已正確註冊（不是警告訊息）
- 但登入伺服器連線失敗

**最常見原因（按機率排序）：**

#### 1. 帳號或密碼錯誤 (70%)

```bash
# 檢查 .env 檔案
cat .env

# 確認設定正確
CAPITAL_USER_ID=你的帳號
CAPITAL_PASSWORD=你的密碼
CAPITAL_ENVIRONMENT=2
```

**注意事項：**
- 密碼區分大小寫
- 不要有多餘的空格
- 特殊字符要正確處理

#### 2. 連線環境設定錯誤 (20%)

**環境對照表：**

| 環境代碼 | 說明 | 適用帳號 |
|---------|------|---------|
| 0 | 正式環境 | 正式交易帳號 |
| 2 | 測試環境 | 測試帳號 |

**常見錯誤：**
- 正式帳號使用測試環境（2）
- 測試帳號使用正式環境（0）

```python
# 正式帳號
login.set_authority(0)

# 測試帳號
login.set_authority(2)
```

#### 3. 測試帳號未申請 (5%)

測試環境需要專門的測試帳號：
- 向群益申請測試帳號
- 或改用正式環境（`CAPITAL_ENVIRONMENT=0`）

#### 4. 網路連線問題 (3%)

```bash
# 測試網路連線
ping api.capital.com.tw

# 檢查防火牆設定
```

可能的問題：
- 公司防火牆封鎖
- VPN 或代理設定問題
- 網路連線不穩定

#### 5. 伺服器維護 (2%)

群益伺服器可能正在維護：
- 檢查群益官網公告
- 聯繫客服確認
- 稍後再試

**診斷工具：**

```bash
# 執行詳細診斷
cd capital
python test_login_debug.py
```

診斷腳本會提供詳細的錯誤分析和建議。

**詳細說明：** 參考 [docs/login_error_analysis.md](login_error_analysis.md)

---

### 5. 其他登入失敗原因

**錯誤訊息：**
```
登入失敗: [其他錯誤訊息]
```

**通用診斷步驟：**

#### 帳號密碼檢查
```python
# 確認環境變數設定正確
# 檢查 .env 檔案
CAPITAL_USER_ID=正確的帳號
CAPITAL_PASSWORD=正確的密碼
```

#### 連線環境確認
```python
# 測試帳號應使用測試環境
login.set_authority(2)  # 2 = 測試環境

# 正式帳號應使用正式環境
login.set_authority(0)  # 0 = 正式環境
```

#### 網路連線測試
- 確認防火牆設定
- 檢查網路連線
- 確認群益伺服器狀態

---

### 4. 權限不足

**錯誤訊息：**
```
Access Denied / 權限不足
```

**解決方案：**

#### 以系統管理員身分執行
```bash
# Windows: 右鍵點擊 cmd 或 PowerShell，選擇「以系統管理員身分執行」
```

#### 檢查憑證
```python
# 確認已安裝有效憑證
login.read_cert()
```

---

### 5. ImportError: DLL load failed

**錯誤訊息：**
```
ImportError: DLL load failed while importing...
```

**原因：**
- 缺少 Visual C++ 執行階段環境
- 缺少相依的系統 DLL

**解決方案：**

#### 安裝 Visual C++ Redistributable
下載並安裝 Microsoft Visual C++ Redistributable：
- [Visual C++ 2015-2022 Redistributable (x64)](https://aka.ms/vs/17/release/vc_redist.x64.exe)
- [Visual C++ 2015-2022 Redistributable (x86)](https://aka.ms/vs/17/release/vc_redist.x86.exe)

---

### 6. 登入錯誤：錯誤代碼 602

**錯誤訊息：**
```
ERROR - 登入失敗: 602
```

**說明：**
- **錯誤代碼 602 = 雙因子登入失敗**
- V2.13.35 版本後實施雙因子登入，必須使用綁定下單憑證
- 根據官方文件：「代表憑證可能過期或是未安裝憑證」
- 與錯誤代碼 600（驗證憑證錯誤）和 604（憑證過期）同屬憑證相關錯誤範疇

**常見原因：**

#### 1. 憑證未安裝 (50%)

**檢查方式：**
```bash
# 開啟憑證管理員
certmgr.msc
```

**檢查項目：**
1. 展開「個人」→「憑證」
2. 尋找群益證券相關憑證
3. 確認憑證狀態（有效、未過期）

**解決方案：**
1. 前往[群益金融網 - 憑證專區](https://www.capital.com.tw/)
2. 登入帳號
3. 下載「網路下單憑證」
4. 安裝憑證（密碼通常是身份證字號）

#### 2. 憑證已過期 (30%)

**問題：**
- 憑證超過有效期限
- 憑證已被註銷
- 測試帳號憑證過期未更新

**解決方案：**
1. 開啟憑證管理員檢查憑證有效期
2. 前往群益金融網重新申請憑證
3. 刪除過期憑證，安裝新憑證

#### 3. 憑證與登入ID不匹配 (15%)

**問題：**
- 使用的憑證與登入帳號不對應
- 憑證綁定的身份證字號與帳號不符
- 子帳號憑證問題

**解決方案：**
```python
# 確認使用正確的帳號和對應的憑證
# .env 檔案
CAPITAL_USER_ID=正確的帳號
CAPITAL_PASSWORD=正確的密碼
```

#### 4. 多張憑證造成混淆 (5%)

**問題：**
- 電腦同時存在多張群益憑證
- 有效憑證與過期憑證並存
- 系統無法選擇正確憑證

**解決方案：**
1. 開啟憑證管理員（`certmgr.msc`）
2. 刪除所有過期或無效的群益憑證
3. 只保留最新的有效憑證

**診斷工具：**

建立 `diagnose_cert.py` 檔案：

```python
#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
憑證診斷工具
"""

import os
from capital.login import CapitalLogin

def diagnose_cert():
    print("=" * 60)
    print("群益 API 憑證診斷")
    print("=" * 60)

    login = CapitalLogin()

    # 設定環境
    env = int(os.getenv('CAPITAL_ENVIRONMENT', 0))
    login.set_authority(env)

    # 測試憑證讀取
    print("\n[測試] 讀取憑證...")
    nCode, msg = login.read_cert()

    if nCode == 0:
        print(f"✓ 憑證讀取成功: {msg}")
    else:
        print(f"✗ 憑證讀取失敗: {msg}")
        print(f"錯誤代碼: {nCode}")

        print("\n建議處理步驟：")
        print("1. 開啟憑證管理員：certmgr.msc")
        print("2. 檢查是否有群益憑證")
        print("3. 重新下載並安裝憑證")

if __name__ == "__main__":
    diagnose_cert()
```

**執行診斷：**
```bash
python diagnose_cert.py
```

**憑證相關錯誤代碼對照：**

| 代碼 | 說明 | 處理方式 |
|------|------|----------|
| 600 | 驗證憑證錯誤 | 確認是否安裝有效憑證，刪除無效憑證 |
| **602** | **雙因子登入失敗** | **憑證未安裝或已過期，請重新申請安裝** |
| 604 | 憑證過期或已註銷 | 至群益金融網重新申請憑證 |

**重要提醒：**
- V2.13.35 版本後強制實施雙因子登入
- 必須安裝有效的下單憑證才能登入
- 憑證申請路徑：群益金融網 → 憑證專區 → AP軟體憑證

**詳細說明：** 參考 [docs/error_602_analysis.md](error_602_analysis.md)

---

## 除錯技巧

### 1. 啟用詳細日誌

修改 `src/capital/login.py` 中的日誌等級：

```python
import logging

logging.basicConfig(
    level=logging.DEBUG,  # 改為 DEBUG
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
```

### 2. 檢查 DLL 相依性

使用 Dependency Walker 或類似工具檢查 DLL 相依性：
- 下載 [Dependencies](https://github.com/lucasg/Dependencies)
- 開啟 SKCOM.dll 檢查缺少哪些 DLL

### 3. 測試連線

建立簡單的測試腳本：

```python
import os
import sys

# 測試 1: 檢查 DLL 檔案
dll_path = r"capital\libs\SKCOM.dll"
print(f"DLL 存在: {os.path.exists(dll_path)}")

# 測試 2: 檢查 Python 位元版本
import platform
print(f"Python 位元: {platform.architecture()[0]}")

# 測試 3: 嘗試載入 COM 元件
try:
    import comtypes.client
    comtypes.client.GetModule(dll_path)
    print("✓ COM 元件載入成功")
except Exception as e:
    print(f"✗ COM 元件載入失敗: {e}")

# 測試 4: 檢查生成的模組
try:
    import comtypes.gen.SKCOMLib as sk
    print("✓ SKCOMLib 模組存在")
except Exception as e:
    print(f"✗ SKCOMLib 模組不存在: {e}")
```

---

## 完整檢查清單

使用此清單確認環境設定正確：

- [ ] Python 已安裝（建議 3.8 以上）
- [ ] 虛擬環境已建立並啟動
- [ ] 已安裝所有相依套件 (`pip install -r requirements.txt`)
- [ ] SKCOM.dll 及相關 DLL 都在 `libs/` 目錄
- [ ] DLL 位元版本與 Python 位元版本相符
- [ ] 已安裝 Visual C++ Redistributable
- [ ] .env 檔案已建立並填入正確的帳號密碼
- [ ] 防火牆允許 Python 程式連線
- [ ] 已安裝群益憑證（如需要）

---

## 取得協助

如果以上方法都無法解決問題，請提供以下資訊：

1. 完整的錯誤訊息
2. Python 版本 (`python --version`)
3. Python 位元版本 (`python -c "import platform; print(platform.architecture())"`)
4. 作業系統版本
5. DLL 檔案位置和大小
6. 執行的完整程式碼

---

## 參考資源

- [群益 API 官方文件](https://www.capital.com.tw/)
- [comtypes 文件](https://pythonhosted.org/comtypes/)
- [Python COM 程式設計指南](https://docs.python.org/3/library/ctypes.html)
