#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
錯誤 602 專用診斷工具
"""

import os
import sys
from pathlib import Path

# 設定輸出編碼
if sys.platform == "win32":
    import codecs
    sys.stdout = codecs.getwriter("utf-8")(sys.stdout.detach())

# 加入專案路徑
# __file__ 是 tests/diagnose_602.py
# parent 是 tests/
# parent.parent 是 capital/ (專案根目錄)
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from capital.login import CapitalLogin
from dotenv import load_dotenv

def diagnose_error_602():
    print("=" * 70)
    print("錯誤 602 診斷工具")
    print("=" * 70)

    # 載入環境變數
    load_dotenv()

    user_id = os.getenv('CAPITAL_USER_ID')
    password = os.getenv('CAPITAL_PASSWORD')
    environment = int(os.getenv('CAPITAL_ENVIRONMENT', 0))

    if not user_id or not password:
        print("\n✗ 錯誤：環境變數未設定")
        print("請確認 .env 檔案包含:")
        print("  CAPITAL_USER_ID=你的帳號")
        print("  CAPITAL_PASSWORD=你的密碼")
        print("  CAPITAL_ENVIRONMENT=0 或 2")
        return

    print(f"\n✓ 帳號: {user_id}")
    print(f"✓ 環境: {environment} ({'正式' if environment == 0 else '測試'})")

    # 建立登入物件
    print("\n[步驟 1] 建立登入物件")
    print("-" * 70)
    try:
        login = CapitalLogin()
        print("✓ 登入物件建立成功")
    except Exception as e:
        print(f"✗ 建立失敗: {e}")
        return

    # 設定環境
    print("\n[步驟 2] 設定連線環境")
    print("-" * 70)
    try:
        nCode, msg = login.set_authority(environment)
        if nCode == 0:
            print(f"✓ 設定成功: {msg}")
        else:
            print(f"✗ 設定失敗: {msg}")
            return
    except Exception as e:
        print(f"✗ 發生錯誤: {e}")
        return

    # 關鍵：讀取憑證
    print("\n[步驟 3] 讀取憑證 ⭐ 關鍵步驟")
    print("-" * 70)
    try:
        nCode, msg = login.read_cert()

        if nCode == 0:
            print(f"✓✓✓ 憑證讀取成功！")
            print(f"訊息: {msg}")
            print("\n憑證狀態正常，可以繼續登入。")
            print("如果登入時仍出現錯誤 602，請檢查：")
            print("  1. 憑證是否與登入ID匹配")
            print("  2. 是否有多張憑證造成混淆")

        elif nCode == 602:
            print(f"✗✗✗ 錯誤 602：雙因子登入失敗")
            print(f"訊息: {msg}")

            print("\n" + "=" * 70)
            print("診斷結果：憑證問題")
            print("=" * 70)

            print("\n【原因分析】")
            print("錯誤 602 表示：憑證未安裝或已過期")

            print("\n【解決方案】")
            print("\n▶ 方案 1：檢查憑證（立即執行）")
            print("  1. 按 Windows + R")
            print("  2. 輸入：certmgr.msc")
            print("  3. 展開「個人」→「憑證」")
            print("  4. 查找群益證券憑證")
            print("  5. 檢查憑證有效期限")

            print("\n▶ 方案 2：申請新憑證（如果沒有憑證或已過期）")
            print("  1. 前往群益金融網：https://www.capital.com.tw/")
            print("  2. 登入帳號")
            print("  3. 憑證專區 → AP軟體憑證")
            print("  4. 立即申請/展延")
            print("  5. 下載憑證精靈 (RAWinApp)")
            print("  6. 輸入身分證字號 + 密碼")
            print("  7. 完成憑證申請與安裝")

            print("\n▶ 方案 3：清理多餘憑證（如果有多張憑證）")
            print("  1. 在 certmgr.msc 中")
            print("  2. 刪除所有過期或無效的群益憑證")
            print("  3. 只保留最新的有效憑證")

        else:
            print(f"✗ 憑證讀取失敗")
            print(f"錯誤代碼: {nCode}")
            print(f"訊息: {msg}")

            print("\n建議：")
            print("  1. 查看錯誤代碼對照表")
            print("  2. 參考 docs/error_602_analysis.md")
            print("  3. 聯繫群益客服：(02) 2700-8899")

    except Exception as e:
        print(f"✗ 發生異常: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    try:
        diagnose_error_602()
    except KeyboardInterrupt:
        print("\n\n程式已中斷")
    except Exception as e:
        print(f"\n發生錯誤: {e}")
        import traceback
        traceback.print_exc()
