SKCenterLib_Login()  #使用群益API不管報價、下單、回報一定都要先登入
SKQuoteLib_EnterMonitor() #使用報價前要先呼叫的function
SKQuoteLib_RequestStocks() #告訴群益API你想要什麼股票的報價
OnNotifyQuote()  #SKQuoteLib_RequestStocks()的callback function
SKQuoteLib_GetStockByIndex() #取得商品的詳細資訊
SKOrderLib_Initialize() #下單要先初始的函式
ReadCertByID() #讀取憑證
GetUserAccount() #讀取帳戶基本資料
OnAccount() #GetUserAccount()的callback function
SendStockOrder() #下單送單函式
SKReplyLib_ConnectByID() #連接群益回報主機
OnNewData() #SKReplyLib_ConnectByID() 的callback function
