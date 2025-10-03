# 群益 API 函式使用說明

## 1. SKCenterLib_Login()
**用途：** 使用群益API進行登入，不管報價、下單、回報都必須先登入

**使用方法：**
```python
import comtypes.client
comtypes.client.GetModule(r'SKCOM.dll')
import comtypes.gen.SKCOMLib as sk

# 建立 CenterLib 物件
m_pSKCenter = comtypes.client.CreateObject(sk.SKCenterLib, interface=sk.ISKCenterLib)

# 登入
nCode = m_pSKCenter.SKCenterLib_Login(userID, password)
```

**參數說明：**
- `userID`: 使用者帳號
- `password`: 使用者密碼

**回傳值：**
- `nCode`: 回傳代碼，可透過 `SKCenterLib_GetReturnCodeMessage(nCode)` 取得訊息

---

## 2. SKQuoteLib_EnterMonitor()
**用途：** 使用報價功能前必須先呼叫的函式

**使用方法：**
```python
import comtypes.gen.SKCOMLib as sk

# 建立 QuoteLib 物件
m_pSKQuote = comtypes.client.CreateObject(sk.SKQuoteLib, interface=sk.ISKQuoteLib)

# 進入監控
nCode = m_pSKQuote.SKQuoteLib_EnterMonitor()
```

**回傳值：**
- `nCode`: 回傳代碼

---

## 3. SKQuoteLib_RequestStocks()
**用途：** 告訴群益API你想要訂閱哪些股票的報價

**使用方法：**
```python
# 訂閱股票報價
nCode = m_pSKQuote.SKQuoteLib_RequestStocks(pageNo, stockNos)
```

**參數說明：**
- `pageNo`: 頁碼編號
- `stockNos`: 股票代碼（多個股票用逗號分隔）

**回傳值：**
- `nCode`: 回傳代碼

---

## 4. OnNotifyQuote()
**用途：** SKQuoteLib_RequestStocks() 的 callback function，接收報價資料

**使用方法：**
```python
# 建立事件處理類別
class SKQuoteLibEvent:
    def OnNotifyQuote(self, sMarketNo, sStockIdx):
        # 處理報價通知
        pass

# 註冊事件
SKQuoteEvent = SKQuoteLibEvent()
SKQuoteEventHandler = comtypes.client.GetEvents(m_pSKQuote, SKQuoteEvent)
```

**參數說明：**
- `sMarketNo`: 市場代號
- `sStockIdx`: 股票索引

---

## 5. SKQuoteLib_GetStockByIndex()
**用途：** 取得商品的詳細資訊

**使用方法：**
```python
# 透過索引取得股票資訊
pStock = m_pSKQuote.SKQuoteLib_GetStockByIndex(sMarketNo, sStockIdx)
```

**參數說明：**
- `sMarketNo`: 市場代號
- `sStockIdx`: 股票索引

**回傳值：**
- `pStock`: 股票詳細資訊物件

---

## 6. SKOrderLib_Initialize()
**用途：** 下單前必須先初始化的函式

**使用方法：**
```python
# 建立 OrderLib 物件
m_pSKOrder = comtypes.client.CreateObject(sk.SKOrderLib, interface=sk.ISKOrderLib)

# 初始化下單元件
nCode = m_pSKOrder.SKOrderLib_Initialize()
```

**回傳值：**
- `nCode`: 回傳代碼

**範例位置：** LoginForm.py:167, 271, TSOrder.py:178, 271

---

## 7. ReadCertByID()
**用途：** 讀取憑證

**使用方法：**
```python
# 讀取指定使用者的憑證
nCode = m_pSKOrder.ReadCertByID(userID)
```

**參數說明：**
- `userID`: 使用者ID

**回傳值：**
- `nCode`: 回傳代碼

**範例位置：** LoginForm.py:520-525

---

## 8. GetUserAccount()
**用途：** 讀取使用者帳戶基本資料

**使用方法：**
```python
# 取得使用者帳戶資料
nCode = m_pSKOrder.GetUserAccount()
```

**回傳值：**
- `nCode`: 回傳代碼

**說明：** 此函式會觸發 OnAccount 事件回傳帳戶資料

**範例位置：** LoginForm.py:168, 272, TSOrder.py:179, 272

---

## 9. OnAccount()
**用途：** GetUserAccount() 的 callback function，接收帳戶資訊

**使用方法：**
```python
# 建立 OrderLib 事件處理類別
class SKOrderLibEvent:
    def OnAccount(self, bstrLogInID, bstrAccountData):
        # 解析帳戶資料
        values = bstrAccountData.split(',')
        # broker ID (IB)4碼 + 帳號7碼
        Account = values[1] + values[3]
        # 儲存帳號資訊
        pass

# 註冊事件
SKOrderEvent = SKOrderLibEvent()
SKOrderLibEventHandler = comtypes.client.GetEvents(m_pSKOrder, SKOrderEvent)
```

**參數說明：**
- `bstrLogInID`: 登入ID
- `bstrAccountData`: 帳戶資料（逗號分隔的字串）

**範例位置：** LoginForm.py:60-78, TSOrder.py:45-63, Reply.py:173-191

---

## 10. SendStockOrder()
**用途：** 證券下單送單函式

**使用方法：**
```python
# 建立下單物件
pOrder = sk.STOCKORDER()
pOrder.bstrFullAccount = account           # 完整帳號
pOrder.bstrStockNo = stockNo               # 股票代碼
pOrder.sPrime = 0                          # 0:上市上櫃, 1:興櫃
pOrder.sPeriod = 0                         # 0:盤中, 1:盤後, 2:零股
pOrder.sFlag = 0                           # 0:現股, 1:融資, 2:融券, 3:無券
pOrder.sBuySell = 0                        # 0:買進, 1:賣出
pOrder.bstrPrice = "100.5"                 # 委託價
pOrder.nQty = 1                            # 委託量（張數）
pOrder.nTradeType = 0                      # 0:ROD, 1:IOC, 2:FOK
pOrder.nSpecialTradeType = 2               # 1:市價, 2:限價

# 送出委託（bAsyncOrder: True=非同步, False=同步）
bstrMessage, nCode = m_pSKOrder.SendStockOrder(userID, bAsyncOrder, pOrder)
```

**參數說明：**
- `userID`: 使用者ID
- `bAsyncOrder`: 是否為非同步委託（True/False）
- `pOrder`: 委託單物件

**回傳值：**
- `bstrMessage`: 回傳訊息
- `nCode`: 回傳代碼

**範例位置：** TSOrder.py:786-836

---

## 11. SKReplyLib_ConnectByID()
**用途：** 連接群益回報主機

**使用方法：**
```python
# 建立 ReplyLib 物件
m_pSKReply = comtypes.client.CreateObject(sk.SKReplyLib, interface=sk.ISKReplyLib)

# 連線到回報主機
nCode = m_pSKReply.SKReplyLib_ConnectByID(userID)
```

**參數說明：**
- `userID`: 使用者ID

**回傳值：**
- `nCode`: 回傳代碼

**範例位置：** Reply.py:493-500

---

## 12. OnNewData()
**用途：** SKReplyLib_ConnectByID() 的 callback function，接收回報資料

**使用方法：**
```python
# 建立 ReplyLib 事件處理類別
class SKReplyLibEvent:
    def OnNewData(self, bstrUserID, bstrData):
        # 處理回報資料
        values = bstrData.split(',')
        MarketType = values[1]  # 市場類型

        # 根據市場類型處理不同的回報
        if MarketType == "TS":
            # 證券回報
            pass
        elif MarketType == "TF":
            # 期貨回報
            pass
        # ... 其他市場類型
        pass

# 註冊事件
SKReplyEvent = SKReplyLibEvent()
SKReplyLibEventHandler = comtypes.client.GetEvents(m_pSKReply, SKReplyEvent)
```

**參數說明：**
- `bstrUserID`: 使用者ID
- `bstrData`: 回報資料（逗號分隔的字串）

**市場類型代碼：**
- TS: 證券
- TA: 盤後
- TL: 零股
- TP: 興櫃
- TC: 盤中零股
- TF: 期貨
- TO: 選擇權
- OF: 海外期貨
- OO: 海外選擇權
- OS: 複委託

**範例位置：** Reply.py:68-106

---

## 完整使用流程範例

```python
import comtypes.client

# 1. 載入 COM 元件
comtypes.client.GetModule(r'SKCOM.dll')
import comtypes.gen.SKCOMLib as sk

# 2. 建立物件
m_pSKCenter = comtypes.client.CreateObject(sk.SKCenterLib, interface=sk.ISKCenterLib)
m_pSKOrder = comtypes.client.CreateObject(sk.SKOrderLib, interface=sk.ISKOrderLib)
m_pSKReply = comtypes.client.CreateObject(sk.SKReplyLib, interface=sk.ISKReplyLib)

# 3. 登入
nCode = m_pSKCenter.SKCenterLib_Login("userID", "password")

# 4. 初始化下單元件
nCode = m_pSKOrder.SKOrderLib_Initialize()

# 5. 取得帳戶資料
nCode = m_pSKOrder.GetUserAccount()

# 6. 讀取憑證
nCode = m_pSKOrder.ReadCertByID("userID")

# 7. 連接回報主機
nCode = m_pSKReply.SKReplyLib_ConnectByID("userID")

# 8. 下單
pOrder = sk.STOCKORDER()
# ... 設定委託單參數
bstrMessage, nCode = m_pSKOrder.SendStockOrder("userID", False, pOrder)
```
