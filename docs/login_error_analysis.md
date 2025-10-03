# 登入錯誤分析

## SK_ERROR_TELNET_LOGINSERVER_FAIL

### 錯誤訊息
```
ERROR - 登入失敗: SK_ERROR_TELNET_LOGINSERVER_FAIL
```

### 問題說明

這個錯誤表示 **無法連接到群益登入伺服器** 或 **連接失敗**。

與之前的 `SK_WARNING_REGISTER_REPLYLIB_ONREPLYMESSAGE_FIRST` 不同：
- ✅ 事件處理器已正確註冊
- ✅ DLL 已正確載入
- ❌ **但無法連接到登入伺服器**

---

## 可能原因

### 1. 帳號或密碼錯誤
最常見的原因是帳號密碼不正確。

**檢查方式：**
```bash
# 檢查 .env 檔案
cat .env

# 確認內容
CAPITAL_USER_ID=你的帳號
CAPITAL_PASSWORD=你的密碼
CAPITAL_ENVIRONMENT=2
```

**常見錯誤：**
- 帳號或密碼打錯
- 密碼包含特殊字符但未正確處理
- 複製貼上時帶有多餘的空格

---

### 2. 測試環境帳號問題

**如果使用測試環境（CAPITAL_ENVIRONMENT=2）：**

測試環境帳號通常需要：
1. **申請測試帳號**
   - 測試帳號與正式帳號是分開的
   - 需要向群益申請測試環境帳號

2. **測試帳號格式可能不同**
   - 有些測試帳號格式為：`原帳號_test` 或特定格式
   - 請確認群益提供的測試帳號格式

**解決方案：**
- 確認您有測試環境的帳號
- 或改用正式環境（`CAPITAL_ENVIRONMENT=0`）進行測試

---

### 3. 網路連線問題

**檢查網路連線：**

```bash
# 測試網路連線
ping api.capital.com.tw

# 檢查防火牆設定
# 確保允許 Python 程式連接外部網路
```

**可能的網路問題：**
- 公司內部網路限制
- 防火牆封鎖
- VPN 或代理設定問題
- DNS 解析問題

**解決方案：**
1. 檢查防火牆設定，允許 Python 程式連接網路
2. 如果在公司網路，諮詢 IT 部門
3. 嘗試關閉 VPN 或代理後再試

---

### 4. 連線環境設定錯誤

**環境設定對照表：**

| 環境代碼 | 說明 | 適用帳號 |
|---------|------|---------|
| 0 | 正式環境 | 正式交易帳號 |
| 1 | 正式環境 SGX | 新加坡交易所 |
| 2 | 測試環境 | 測試帳號 |
| 3 | 測試環境 SGX | 測試帳號（新加坡） |

**常見錯誤：**
- 正式帳號使用測試環境（2）
- 測試帳號使用正式環境（0）

**解決方案：**
```python
# 正式帳號
login.set_authority(0)

# 測試帳號
login.set_authority(2)
```

---

### 5. 伺服器維護或服務中斷

**檢查伺服器狀態：**

群益 API 伺服器可能因為：
- 定期維護
- 系統升級
- 臨時故障

**解決方案：**
1. 檢查群益官網公告
2. 諮詢客服確認伺服器狀態
3. 稍後再試

**維護時間（一般）：**
- 平日：無維護
- 週末：可能有維護
- 國定假日：可能有維護

---

### 6. API 版本不相容

**確認 API 版本：**
```python
from capital.login import CapitalLogin

login = CapitalLogin()
version = login.get_api_version()
print(f"API 版本: {version}")
# 應該顯示: 2.13.57_x64
```

**如果版本不匹配：**
- 重新註冊 DLL
- 確認使用正確的 DLL 版本

---

## 診斷步驟

### 步驟 1：確認基本資訊

```python
# 執行診斷腳本
cd capital
python -c "
import os
from dotenv import load_dotenv

load_dotenv()

print('=== 環境設定檢查 ===')
print(f'帳號: {os.getenv(\"CAPITAL_USER_ID\", \"未設定\")}')
print(f'密碼長度: {len(os.getenv(\"CAPITAL_PASSWORD\", \"\"))} 字元')
print(f'環境: {os.getenv(\"CAPITAL_ENVIRONMENT\", \"未設定\")}')
"
```

### 步驟 2：測試網路連線

```python
# 測試 API 物件建立
cd capital
python test_dll.py
```

應該看到：
```
✓ SKCenterLib 物件建立成功
  API 版本: 2.13.57_x64
```

### 步驟 3：測試登入（詳細模式）

建立測試腳本 `test_login_debug.py`：

```python
import os
import sys
import logging
from pathlib import Path
from dotenv import load_dotenv

# 設定詳細日誌
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

sys.path.insert(0, str(Path(__file__).parent / "src"))

from capital.login import CapitalLogin

# 載入環境變數
load_dotenv()

user_id = os.getenv('CAPITAL_USER_ID')
password = os.getenv('CAPITAL_PASSWORD')
environment = int(os.getenv('CAPITAL_ENVIRONMENT', 2))

print("=" * 60)
print("登入診斷測試")
print("=" * 60)
print(f"\n帳號: {user_id}")
print(f"密碼: {'*' * len(password)} ({len(password)} 字元)")
print(f"環境: {environment} ({'測試' if environment == 2 else '正式'})")
print()

# 建立登入物件
login = CapitalLogin()

# 取得 API 版本
version = login.get_api_version()
print(f"API 版本: {version}")

# 設定環境
nCode, msg = login.set_authority(environment)
print(f"設定環境: {msg}")

# 嘗試登入
print("\n正在登入...")
nCode, msg = login.login(user_id, password)

if nCode == 0:
    print(f"✓ 登入成功")
else:
    print(f"✗ 登入失敗")
    print(f"  錯誤代碼: {nCode}")
    print(f"  錯誤訊息: {msg}")

    # 提供診斷建議
    print("\n診斷建議：")
    if "LOGINSERVER_FAIL" in msg:
        print("1. 檢查帳號密碼是否正確")
        print("2. 確認使用正確的連線環境（測試/正式）")
        print("3. 檢查網路連線")
        print("4. 確認群益伺服器運作正常")
```

執行：
```bash
python test_login_debug.py
```

---

## 解決方案總結

### 最常見的原因（按機率排序）：

1. **帳號或密碼錯誤** (70%)
   - 解決：仔細檢查 `.env` 檔案中的帳號密碼
   - 注意：密碼區分大小寫

2. **環境設定錯誤** (20%)
   - 解決：確認正式帳號用環境0，測試帳號用環境2

3. **測試帳號未申請** (5%)
   - 解決：向群益申請測試帳號，或改用正式環境

4. **網路問題** (3%)
   - 解決：檢查防火牆、VPN、網路連線

5. **伺服器維護** (2%)
   - 解決：稍後再試，或聯繫客服

---

## 快速檢查清單

- [ ] 帳號密碼正確無誤
- [ ] 密碼沒有多餘的空格
- [ ] 環境設定正確（測試帳號用2，正式帳號用0）
- [ ] 網路連線正常
- [ ] 防火牆允許連線
- [ ] 群益伺服器運作正常
- [ ] API 版本正確（2.13.57_x64）
- [ ] DLL 已正確註冊
- [ ] 事件處理器已註冊

---

## 如果問題持續

### 1. 聯繫群益客服

提供以下資訊：
- 使用的 API 版本
- 錯誤訊息
- 使用的環境（測試/正式）
- 帳號（不要提供密碼）

### 2. 檢查系統日誌

查看 `logs/capital.log`（如果有設定日誌檔案）

### 3. 使用群益官方範例測試

使用 `CapitalAPI_2.13.57_PythonExample` 中的範例程式測試，
確認是否為本專案的問題或帳號問題。

---

## 參考資料

- [docs/introduction.md](introduction.md) - API 使用說明
- [docs/troubleshooting.md](troubleshooting.md) - 錯誤排除指南
- [docs/login_warning_fix.md](login_warning_fix.md) - 登入警告修正
- [群益官方文件] - 策略王COM元件使用說明
