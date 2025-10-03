# 正式環境 vs 測試環境

## 環境比較

### 環境代碼對照表

| 環境代碼 | 說明 | 適用帳號 | 用途 |
|---------|------|---------|------|
| 0 | 正式環境 | 正式交易帳號 | **真實交易**，會實際成交 |
| 1 | 正式環境 SGX | 正式交易帳號（新加坡） | 新加坡交易所交易 |
| 2 | 測試環境 | 測試帳號 | 測試功能，不會實際成交 |
| 3 | 測試環境 SGX | 測試帳號（新加坡） | 新加坡測試環境 |

---

## 🔴 正式環境 (Environment = 0)

### 特點

✅ **優點：**
- 使用正式交易帳號
- 不需要額外申請測試帳號
- 連接真實交易伺服器
- 即時市場數據

⚠️ **注意事項：**
- **所有委託都是真實的**
- **會實際成交並扣款**
- **無法撤銷錯誤交易**
- 需要謹慎使用

### 使用方式

**1. 設定環境變數：**
```ini
# .env 檔案
CAPITAL_USER_ID=你的正式帳號
CAPITAL_PASSWORD=你的密碼
CAPITAL_ENVIRONMENT=0           # ← 正式環境
```

**2. 程式碼設定：**
```python
from capital.login import CapitalLogin

login = CapitalLogin()
login.set_authority(0)  # 設定為正式環境
login.login(user_id, password)
```

### 適用情境

✅ **適合：**
- 實際交易
- 測試帳號申請不到
- 開發完成後的最終測試
- 小額交易測試（自行承擔風險）

❌ **不適合：**
- 學習 API 使用
- 開發階段測試
- 不確定程式邏輯是否正確
- 頻繁測試

### 風險提示

🚨 **重要警告：**

1. **真實交易風險**
   - 委託會真實送出
   - 成交會真實扣款
   - 錯誤無法撤銷

2. **建議防護措施**
   ```python
   # 在正式環境加入安全檢查
   def safe_order(login, stock_no, qty, price):
       # 1. 確認環境
       if os.getenv('CAPITAL_ENVIRONMENT') == '0':
           # 2. 二次確認
           confirm = input(f"正式環境！確定要買入 {stock_no} {qty}股 @ {price}? (yes/no): ")
           if confirm.lower() != 'yes':
               print("取消委託")
               return

       # 3. 限制交易金額
       max_amount = 10000  # 單筆最高金額
       if qty * float(price) > max_amount:
           print(f"超過單筆限額 {max_amount}")
           return

       # 4. 執行委託
       login.send_order(stock_no, qty, price)
   ```

3. **測試建議**
   - 先在紙上交易測試邏輯
   - 使用極小數量測試（1股）
   - 選擇低價股票測試
   - 非交易時段測試（委託不會成交）

---

## 🟢 測試環境 (Environment = 2)

### 特點

✅ **優點：**
- 完全模擬環境
- 不會真實成交
- 可以安全測試
- 學習 API 使用的理想環境

❌ **缺點：**
- 需要額外申請測試帳號
- 可能沒有即時市場數據
- 部分功能可能受限

### 使用方式

**1. 設定環境變數：**
```ini
# .env 檔案
CAPITAL_USER_ID=你的測試帳號    # ← 測試帳號可能格式不同
CAPITAL_PASSWORD=測試密碼
CAPITAL_ENVIRONMENT=2           # ← 測試環境
```

**2. 程式碼設定：**
```python
from capital.login import CapitalLogin

login = CapitalLogin()
login.set_authority(2)  # 設定為測試環境
login.login(test_user_id, test_password)
```

### 測試帳號申請

**如何取得測試帳號：**

1. **聯繫群益客服**
   - 電話：(02) 2700-8899
   - 線上客服：群益證券官網

2. **說明需求**
   - 告知要申請 API 測試帳號
   - 提供正式帳號資訊
   - 說明測試目的

3. **等待開通**
   - 通常需要 1-3 個工作天
   - 會收到測試帳號和密碼

**測試帳號格式（可能）：**
- `原帳號_test`
- 或群益提供的專用測試帳號

### 適用情境

✅ **適合：**
- 學習 API 使用
- 開發新功能
- 測試交易邏輯
- 頻繁測試
- 教學示範

❌ **不適合：**
- 實際交易
- 沒有測試帳號時

---

## ⚖️ 如何選擇環境

### 決策流程

```
開始
  │
  ├─ 有測試帳號？
  │   ├─ 是 → 使用測試環境 (2) ✅ 推薦
  │   └─ 否 → 繼續
  │
  ├─ 是否要實際交易？
  │   ├─ 是 → 使用正式環境 (0) ⚠️ 謹慎
  │   └─ 否 → 繼續
  │
  ├─ 開發/測試階段？
  │   ├─ 是 → 申請測試帳號 → 使用測試環境 (2)
  │   └─ 否 → 使用正式環境 (0) ⚠️ 小心
  │
  └─ 結束
```

### 建議方案

**方案 1：有測試帳號**
```ini
CAPITAL_ENVIRONMENT=2  # 測試環境
```
✅ 最佳選擇，安全無風險

**方案 2：沒有測試帳號 + 只是學習**
```ini
CAPITAL_ENVIRONMENT=0  # 正式環境
```
⚠️ 可以連接，但**不要送出任何委託**
- 只測試登入、查詢功能
- 不要呼叫下單函式
- 謹慎使用

**方案 3：沒有測試帳號 + 要實際交易**
```ini
CAPITAL_ENVIRONMENT=0  # 正式環境
```
✅ 正確選擇，但要：
- 確保程式邏輯正確
- 先用小額測試
- 做好風險控管

---

## 🔧 環境切換

### 快速切換環境

**方法 1：修改 .env 檔案**
```ini
# 測試環境
CAPITAL_ENVIRONMENT=2

# 正式環境
CAPITAL_ENVIRONMENT=0
```

**方法 2：程式碼中切換**
```python
import os
from capital.login import CapitalLogin

# 讀取環境變數
env = int(os.getenv('CAPITAL_ENVIRONMENT', 2))

# 可以覆寫
env = 0  # 強制使用正式環境（謹慎！）

login = CapitalLogin()
login.set_authority(env)
```

**方法 3：執行時指定**
```python
import sys
from capital.login import CapitalLogin

# 從命令列參數讀取
# python main.py --env=0  (正式)
# python main.py --env=2  (測試)

if '--env=0' in sys.argv:
    env = 0
elif '--env=2' in sys.argv:
    env = 2
else:
    env = 2  # 預設測試環境

login = CapitalLogin()
login.set_authority(env)
```

---

## 🛡️ 安全建議

### 開發階段

```python
# 設定環境檢查
import os

# 強制在開發階段使用測試環境
if os.getenv('DEBUG', 'True') == 'True':
    REQUIRED_ENV = 2  # 測試環境
    current_env = int(os.getenv('CAPITAL_ENVIRONMENT', 2))

    if current_env != REQUIRED_ENV:
        raise Exception(f"開發模式必須使用測試環境！當前環境：{current_env}")
```

### 生產階段

```python
# 加入確認機制
def confirm_production_order():
    """正式環境委託確認"""
    env = int(os.getenv('CAPITAL_ENVIRONMENT', 2))

    if env == 0:  # 正式環境
        print("⚠️  警告：正式環境！這是真實交易！")
        confirm = input("確定要執行委託？(輸入 CONFIRM 確認): ")
        if confirm != "CONFIRM":
            raise Exception("取消委託")
        return True
    return True

# 使用
if confirm_production_order():
    login.send_order(...)
```

---

## 📊 常見問題

### Q1: 測試環境登入失敗怎麼辦？

**A:** 測試環境需要測試帳號，如果沒有：
1. 向群益申請測試帳號
2. 或改用正式環境（但不要下單）

```ini
# 改用正式環境
CAPITAL_ENVIRONMENT=0
```

### Q2: 正式環境可以測試功能嗎？

**A:** 可以，但**只能測試查詢功能**：
- ✅ 登入
- ✅ 取得帳戶資訊
- ✅ 查詢報價
- ✅ 查詢庫存
- ❌ **不要下單！**

### Q3: 如何確認目前在哪個環境？

**A:** 檢查環境設定：

```python
import os
from capital.login import CapitalLogin

env = int(os.getenv('CAPITAL_ENVIRONMENT', 2))
env_name = {0: "正式環境", 2: "測試環境"}.get(env, "未知")

print(f"當前環境：{env_name} ({env})")

# 或查看 .env 檔案
# cat .env
```

### Q4: 正式環境和測試環境的 API 功能一樣嗎？

**A:** 基本上一樣，但：
- 測試環境：模擬交易，不會實際成交
- 正式環境：真實交易，會實際成交扣款

---

## 總結

### 測試環境 (2)

| 項目 | 說明 |
|------|------|
| 安全性 | ✅✅✅ 完全安全 |
| 適用 | 學習、開發、測試 |
| 需求 | 測試帳號 |
| 風險 | 無 |

### 正式環境 (0)

| 項目 | 說明 |
|------|------|
| 安全性 | ⚠️⚠️⚠️ 真實交易 |
| 適用 | 實際交易、生產環境 |
| 需求 | 正式帳號 |
| 風險 | 高（會實際成交） |

### 建議

1. **優先使用測試環境** - 安全無風險
2. **申請測試帳號** - 值得等待
3. **正式環境謹慎使用** - 確保程式正確
4. **加入安全機制** - 防止誤操作

---

## 參考資料

- [登入錯誤分析](login_error_analysis.md)
- [錯誤排除指南](troubleshooting.md)
- [快速參考卡](../ERRORS_QUICKREF.md)
