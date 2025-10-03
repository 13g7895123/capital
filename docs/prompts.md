1. capital\docs\requests.md的項目是我要使用的function，幫我前往"CapitalAPI_2.13.57_PythonExample\CapitalAPI_2.13.57_PythonExample\策略王COM元件使用說明_V2.13.57.docx"找出對應的function，告訴我要怎麼使用，寫入capital\docs\introduction.md中
2. 幫我寫一個python專案，環境請用venv，專案資料夾為capital，先寫登入功能吧，出現錯誤，"載入 COM 元件失敗: [WinError -2147312566] 載入類型程式庫/DLL 時發生錯誤。"，元件路徑應該為C:\Jarvis\17_idea\17_capital\capital\libs
3. FileNotFoundError: [WinError 2] 系統找不到指定的檔案。: 'C:\\Jarvis\\17_idea\\17_capital\\libs'，幫我確認一下這是要找哪一支檔案
4. 確認一下為甚麼會提示"ERROR - 登入失敗: SK_ERROR_TELNET_LOGINSERVER_FAIL"，如果直接用正式環境呢
5. 查詢一下文件，"ERROR - 登入失敗: 602"，這是甚麼原因，請確認瀏覽過全部的文件再提供回復
6. 登入前有一個註冊公告的功能需要先執行，幫我確認並補上這一段
7. 我已經完成註冊了，請幫我確認登入功能是否有用到註冊的部分，目前還是602失敗
8. 整理一下capital這個專案的架構，.md檔案請統一放入docs中，其餘的請規畫可調整的專案架構存放
9. 我看妳登入的帳號密碼是hardcode根本沒有用設定檔的資料，另外請不要用測試模式，我只有正式的帳號，我看你的code還是 user_id = "YOUR_USER_ID" password = "YOUR_PASSWORD"，請重新確認
10. 我用 python .\examples\main.py 執行出現這個錯誤，ModuleNotFoundError: No module named 'capital'
11. 我用Windows + R → 輸入 certmgr.msc是有看到憑證的耶，有辦法重新確認嗎