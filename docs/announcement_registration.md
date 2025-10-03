# 註冊公告功能說明

## 概述

根據群益 API 官方文件，**註冊公告是登入的必要步驟**。

> 📌 **重要：** 請於登入 (`SKCenterLib_Login` 或 `SKCenterLib_LoginSetQuote`) 前先註冊公告，建立 `SKReplyLib` 物件及事件 `OnReplyMessage`。

---

## 為什麼需要註冊公告？

### 官方要求

| 項目 | 說明 |
|------|------|
| **必要性** | 登入前的**必要項目** |
| **目的** | 接收系統公告訊息 |
| **錯誤** | 未註冊會導致 `SK_WARNING_REGISTER_REPLYLIB_ONREPLYMESSAGE_FIRST` (2017) |
| **影響** | 無法正常登入 |

### 官方錯誤代碼

| 代碼 | 名稱 | 說明 |
|------|------|------|
| 2017 | SK_WARNING_REGISTER_REPLYLIB_ONREPLYMESSAGE_FIRST | 請（註冊）接收公告再登入<br>請參考單元【註冊公告】 |

---

## 實作要求

### 1. 時機要求

```python
# ✓ 正確順序
1. 建立 SKReplyLib 物件
2. 註冊 OnReplyMessage 事件
3. 登入 (SKCenterLib_Login)

# ✗ 錯誤順序
1. 建立 SKReplyLib 物件
2. 登入 (SKCenterLib_Login)  # ← 錯誤！會失敗
3. 註冊 OnReplyMessage 事件  # ← 太晚了
```

### 2. 實作要求

**必須實作 `OnReplyMessage` 事件並回傳 -1**

```python
def OnReplyMessage(self, bstrUserID, bstrMessages):
    """
    公告訊息事件處理器

    Args:
        bstrUserID: 使用者ID
        bstrMessages: 公告訊息

    Returns:
        必須回傳 -1 作為確認碼
    """
    print(f"【公告】{bstrUserID}: {bstrMessages}")
    return -1  # ← 重要：必須回傳 -1
```

### 3. 事件註冊

```python
# 建立事件處理類別
class SKReplyLibEvent:
    def OnReplyMessage(self, bstrUserID, bstrMessages):
        return -1  # 必須回傳 -1

# 註冊事件處理器
SKReplyEvent = SKReplyLibEvent()
SKReplyLibEventHandler = comtypes.client.GetEvents(
    m_pSKReply,  # SKReplyLib 物件
    SKReplyEvent
)
```

---

## 本專案實作

### 當前實作狀態

✅ **已正確實作** - 在 `capital/src/capital/login.py` 中

### 實作位置

**檔案：** `capital/src/capital/login.py`

**關鍵函式：** `_register_reply_events()`

```python
class CapitalLogin:
    def _create_objects(self):
        """建立 API 物件"""
        # 建立 COM 物件
        self.m_pSKCenter = comtypes.client.CreateObject(...)
        self.m_pSKOrder = comtypes.client.CreateObject(...)
        self.m_pSKReply = comtypes.client.CreateObject(...)

        # ✓ 登入前先註冊事件（第 131 行）
        self._register_reply_events()
        self._register_order_events()

    def _register_reply_events(self):
        """註冊 ReplyLib 事件處理器（第 138 行）"""
        class SKReplyLibEvent:
            def OnReplyMessage(self, bstrUserID, bstrMessages):
                """公告訊息事件（第 146 行）"""
                logger.info(f"OnReplyMessage: {bstrUserID} - {bstrMessages}")
                return -1  # ✓ 回傳 -1（第 149 行）

            # ... 其他事件處理器

        # 註冊事件處理器（第 178-182 行）
        self.SKReplyEvent = SKReplyLibEvent(self)
        self.SKReplyLibEventHandler = comtypes.client.GetEvents(
            self.m_pSKReply,
            self.SKReplyEvent
        )
        logger.info("成功註冊 ReplyLib 事件處理器")

    def login(self, user_id: str, password: str):
        """登入（第 265 行）"""
        if self.m_pSKCenter is None:
            self._create_objects()  # ← 這裡會自動註冊公告

        # 執行登入（第 280 行）
        nCode = self.m_pSKCenter.SKCenterLib_Login(user_id, password)
        # ...
```

### 執行流程

```
使用者呼叫 login()
    ↓
檢查物件是否已建立
    ↓
[否] 呼叫 _create_objects()
    ↓
建立 SKCenterLib、SKOrderLib、SKReplyLib 物件
    ↓
✓ 呼叫 _register_reply_events()  ← 註冊公告
    ↓
✓ 註冊 OnReplyMessage 事件並回傳 -1
    ↓
呼叫 _register_order_events()
    ↓
[是] 執行 SKCenterLib_Login()
    ↓
登入成功 ✓
```

---

## OnReplyMessage 事件說明

### 函式原型

```python
def OnReplyMessage(self, bstrUserID, bstrMessages):
    """
    公告訊息回調函式

    參數:
        bstrUserID (str): 使用者ID
        bstrMessages (str): 公告訊息內容

    回傳:
        int: 必須回傳 -1 作為確認碼
    """
```

### 呼叫時機

| 時機 | 說明 |
|------|------|
| **登入檢查** | 登入前進行 callback 檢查 |
| **系統公告** | 當有公告時主動呼叫 |
| **訊息通知** | 通知公告類訊息 |

### 範例訊息

```
【公告】13g7895123: SKReplyLib_OnReplyMessage:Announcement callback.
```

這表示系統成功檢測到事件處理器已註冊。

---

## 常見問題

### Q1: 如果不註冊會怎樣？

**A:** 登入會失敗，並收到錯誤：

```
SK_WARNING_REGISTER_REPLYLIB_ONREPLYMESSAGE_FIRST (2017)
請（註冊）接收公告再登入
```

### Q2: 為什麼必須回傳 -1？

**A:** 根據官方規範：

> 並在事件處理函式中，回傳指定參數，參數值為 -1。

這是 API 的協議要求，用於確認事件處理器正確運作。

### Q3: OnReplyMessage 只用於登入檢查嗎？

**A:** 不是，它有多種用途：

1. **登入前檢查** - 驗證事件處理器已註冊
2. **系統公告** - 接收群益系統公告
3. **訊息通知** - 接收各類重要訊息

### Q4: 需要做回報連線嗎？

**A:** 根據官方文件：

> 需在登入前先註冊此通知事件—OnReplyMessage，方可正確登入，**不需先做回報連線**。

註冊公告**不需要**先進行回報連線，只需要註冊事件處理器即可。

### Q5: 本專案已經實作了嗎？

**A:** ✅ **是的，已正確實作**

- 位置：`capital/src/capital/login.py`
- 函式：`_register_reply_events()` (第 138 行)
- 時機：在 `login()` 呼叫時自動註冊（第 131 行）
- 回傳值：正確回傳 -1（第 149 行）

### Q6: 我需要手動呼叫註冊函式嗎？

**A:** ❌ **不需要**

當您呼叫 `login()` 時，系統會自動：
1. 建立 API 物件
2. 註冊公告事件
3. 執行登入

**範例：**
```python
from capital.login import CapitalLogin

login = CapitalLogin()
login.set_authority(0)
login.login(user_id, password)  # ← 自動處理所有註冊步驟
```

---

## 測試驗證

### 測試腳本

```python
#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
測試公告註冊功能
"""

import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))

from capital.login import CapitalLogin
from dotenv import load_dotenv

def test_announcement_registration():
    print("=" * 70)
    print("測試公告註冊功能")
    print("=" * 70)

    load_dotenv()

    user_id = os.getenv('CAPITAL_USER_ID')
    password = os.getenv('CAPITAL_PASSWORD')

    # 建立登入物件
    login = CapitalLogin()

    print("\n[檢查] 公告事件處理器是否已註冊...")
    login.set_authority(0)

    # 登入（這會自動註冊公告）
    print("\n[執行] 登入...")
    nCode, msg = login.login(user_id, password)

    print(f"\n登入結果: {msg}")

    if nCode == 0:
        print("\n✓✓✓ 登入成功！")
        print("這表示公告已正確註冊並通過檢查。")
    elif nCode == 2017:  # SK_WARNING_REGISTER_REPLYLIB_ONREPLYMESSAGE_FIRST
        print("\n✗✗✗ 登入失敗：未註冊公告")
        print("錯誤代碼 2017：SK_WARNING_REGISTER_REPLYLIB_ONREPLYMESSAGE_FIRST")
        print("這不應該發生，請檢查程式碼實作。")
    else:
        print(f"\n登入失敗，錯誤代碼：{nCode}")

if __name__ == "__main__":
    test_announcement_registration()
```

### 預期結果

**成功情況：**
```
[INFO] 成功註冊 ReplyLib 事件處理器
[INFO] OnReplyMessage: 13g7895123 - SKReplyLib_OnReplyMessage:Announcement callback.
✓✓✓ 登入成功！
```

**失敗情況（未註冊）：**
```
✗✗✗ 登入失敗
錯誤代碼 2017：SK_WARNING_REGISTER_REPLYLIB_ONREPLYMESSAGE_FIRST
```

---

## 官方文件參考

### 來源文件

**檔案：** `CapitalAPI_2.13.57_PythonExample\PythonExampleV2\策略王COM元件使用說明_PythonExampleV2\3.登入.docx`

### 關鍵章節

1. **註冊公告（必要項目）**
   - 說明必須在登入前註冊
   - 建立 SKReplyLib 物件及 OnReplyMessage 事件
   - 回傳參數值為 -1

2. **OnReplyMessage 事件說明**
   - 函式原型
   - 參數說明
   - 回傳值要求

3. **錯誤代碼說明**
   - 2017: SK_WARNING_REGISTER_REPLYLIB_ONREPLYMESSAGE_FIRST

---

## 相關文件

- [登入錯誤分析](login_error_analysis.md)
- [登入警告修正](login_warning_fix.md)
- [API 函式說明](introduction.md)
- [錯誤快速參考](../ERRORS_QUICKREF.md)

---

## 總結

### 重點提示

✅ **必須在登入前註冊公告**
✅ **OnReplyMessage 必須回傳 -1**
✅ **本專案已正確實作**
✅ **使用者無需手動處理**

### 檢查清單

登入前確認：
- [ ] SKReplyLib 物件已建立
- [ ] OnReplyMessage 事件已註冊
- [ ] OnReplyMessage 回傳 -1
- [ ] 使用 `comtypes.client.GetEvents` 註冊事件處理器

使用本專案時：
- [x] 所有步驟已自動處理
- [x] 只需呼叫 `login()` 即可

---

**版本：** 2.13.57
**最後更新：** 2025-10-03
**實作狀態：** ✅ 已完成並驗證
