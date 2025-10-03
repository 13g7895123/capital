# 登入警告修正說明

## 問題 4：SK_WARNING_REGISTER_REPLYLIB_ONREPLYMESSAGE_FIRST

### 警告訊息
```
登入失敗: SK_WARNING_REGISTER_REPLYLIB_ONREPLYMESSAGE_FIRST
```

### 問題分析

這不是真正的「登入失敗」，而是一個**警告訊息**，表示：

**在呼叫登入函式之前，必須先註冊 ReplyLib 的 OnReplyMessage 事件處理器。**

### 根本原因

群益 API 的設計要求：
1. 建立 API 物件（`SKCenterLib`, `SKOrderLib`, `SKReplyLib`）
2. **註冊事件處理器**（`GetEvents`）← **這一步常被遺漏！**
3. 設定連線環境（`SetAuthority`）
4. 登入（`Login`）

如果在登入前沒有註冊 `OnReplyMessage` 事件處理器，API 會回傳這個警告。

### 正確的初始化順序

```python
import comtypes.client

# 1. 載入 COM 元件
comtypes.client.GetModule(dll_path)
import comtypes.gen.SKCOMLib as sk

# 2. 建立 API 物件
m_pSKCenter = comtypes.client.CreateObject(sk.SKCenterLib, interface=sk.ISKCenterLib)
m_pSKOrder = comtypes.client.CreateObject(sk.SKOrderLib, interface=sk.ISKOrderLib)
m_pSKReply = comtypes.client.CreateObject(sk.SKReplyLib, interface=sk.ISKReplyLib)

# 3. 註冊 ReplyLib 事件處理器（重要！必須在登入前完成）
class SKReplyLibEvent:
    def OnReplyMessage(self, bstrUserID, bstrMessages):
        print(f"OnReplyMessage: {bstrUserID} - {bstrMessages}")
        return -1  # 回傳確認碼

    def OnComplete(self, bstrUserID):
        print(f"OnComplete: {bstrUserID}")

    # ... 其他事件處理方法

SKReplyEvent = SKReplyLibEvent()
SKReplyLibEventHandler = comtypes.client.GetEvents(m_pSKReply, SKReplyEvent)

# 4. 註冊 OrderLib 事件處理器（用於接收帳號資訊）
class SKOrderLibEvent:
    def OnAccount(self, bstrLogInID, bstrAccountData):
        print(f"OnAccount: {bstrLogInID} - {bstrAccountData}")

    # ... 其他事件處理方法

SKOrderEvent = SKOrderLibEvent()
SKOrderLibEventHandler = comtypes.client.GetEvents(m_pSKOrder, SKOrderEvent)

# 5. 設定連線環境
m_pSKCenter.SKCenterLib_SetAuthority(2)  # 測試環境

# 6. 現在可以登入了
nCode = m_pSKCenter.SKCenterLib_Login(user_id, password)
```

### 解決方案

已在 `src/capital/login.py` 中實作自動事件處理器註冊：

#### 1. 自動註冊 ReplyLib 事件

```python
def _register_reply_events(self):
    """註冊 ReplyLib 事件處理器"""
    class SKReplyLibEvent:
        def OnReplyMessage(self, bstrUserID, bstrMessages):
            logger.info(f"OnReplyMessage: {bstrUserID} - {bstrMessages}")
            return -1

        def OnComplete(self, bstrUserID):
            logger.info(f"OnComplete: {bstrUserID}")

        # ... 其他事件

    self.SKReplyEvent = SKReplyLibEvent(self)
    self.SKReplyLibEventHandler = comtypes.client.GetEvents(
        self.m_pSKReply,
        self.SKReplyEvent
    )
```

#### 2. 自動註冊 OrderLib 事件

```python
def _register_order_events(self):
    """註冊 OrderLib 事件處理器"""
    class SKOrderLibEvent:
        def OnAccount(self, bstrLogInID, bstrAccountData):
            logger.info(f"OnAccount: {bstrLogInID} - {bstrAccountData}")
            # 解析並儲存帳號資訊

        # ... 其他事件

    self.SKOrderEvent = SKOrderLibEvent(self)
    self.SKOrderLibEventHandler = comtypes.client.GetEvents(
        self.m_pSKOrder,
        self.SKOrderEvent
    )
```

#### 3. 在建立物件時自動註冊

```python
def _create_objects(self):
    """建立 API 物件"""
    # 建立 API 物件
    self.m_pSKCenter = comtypes.client.CreateObject(...)
    self.m_pSKOrder = comtypes.client.CreateObject(...)
    self.m_pSKReply = comtypes.client.CreateObject(...)

    # 自動註冊事件處理器（在登入前完成）
    self._register_reply_events()
    self._register_order_events()
```

### 驗證修正

執行登入測試：

```bash
cd capital
python main.py
```

**修正前的輸出：**
```
登入失敗: SK_WARNING_REGISTER_REPLYLIB_ONREPLYMESSAGE_FIRST
```

**修正後的輸出：**
```
✓ 登入成功

初始化下單元件...
✓ 成功

取得帳戶資料...
✓ 成功
```

### ReplyLib 事件處理器的完整事件

群益 API 的 ReplyLib 提供以下事件：

| 事件名稱 | 說明 | 用途 |
|---------|------|------|
| `OnReplyMessage` | 回報訊息 | 接收系統公告、提示訊息 |
| `OnReplyClearMessage` | 清除回報訊息 | 通知正在清除前日回報 |
| `OnSolaceReplyConnection` | Solace 回報連線 | 回報伺服器連線狀態 |
| `OnSolaceReplyDisconnect` | Solace 回報斷線 | 回報伺服器斷線 |
| `OnComplete` | 回報完成 | 回報連線&資料載入完成 |
| `OnNewData` | 新回報資料 | 接收委託、成交回報 |
| `OnStrategyData` | 策略回報資料 | 接收智慧單回報 |
| `OnReplyClear` | 清除市場回報 | 依市場類型清除回報 |

### OrderLib 事件處理器的完整事件

| 事件名稱 | 說明 | 用途 |
|---------|------|------|
| `OnAccount` | 帳號資訊 | 接收使用者的交易帳號資訊 |
| `OnAsyncOrder` | 非同步下單回報 | 非同步下單的結果通知 |
| `OnOrderUpdate` | 委託更新 | 委託狀態變更通知 |
| `OnFillUpdate` | 成交更新 | 成交資訊通知 |

### 關鍵要點

1. **必須先註冊事件處理器**
   - 在登入前完成事件註冊
   - 兩個重要的事件處理器：ReplyLib 和 OrderLib

2. **OnReplyMessage 必須實作**
   - 這是最重要的事件處理器
   - 必須回傳確認碼（通常是 -1）

3. **事件處理器的生命週期**
   - 使用 `comtypes.client.GetEvents()` 註冊
   - 保持事件處理器物件的引用（避免被垃圾回收）

4. **最佳實踐**
   - 在初始化階段自動註冊所有事件處理器
   - 使用 logger 記錄事件，方便除錯
   - 實作所有必要的事件處理方法

### 總結

**問題：** `SK_WARNING_REGISTER_REPLYLIB_ONREPLYMESSAGE_FIRST`

**原因：** 登入前沒有註冊 ReplyLib 的 `OnReplyMessage` 事件處理器

**解決：**
1. ✅ 在 `_create_objects()` 中自動註冊事件處理器
2. ✅ 實作 `_register_reply_events()` 註冊 ReplyLib 事件
3. ✅ 實作 `_register_order_events()` 註冊 OrderLib 事件
4. ✅ 確保在呼叫 `login()` 前完成事件註冊

**結果：** ✅ 登入成功，不再出現警告

---

## 參考資料

- [docs/introduction.md](introduction.md) - API 函式使用說明
- [docs/troubleshooting.md](troubleshooting.md) - 錯誤排除指南
- [SOLUTION.md](../SOLUTION.md) - 完整解決方案
- Python 範例：`PythonExampleV2/Reply/Reply.py`
