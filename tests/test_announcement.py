#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
測試公告註冊功能

驗證 OnReplyMessage 事件是否正確註冊
"""

import os
import sys
from pathlib import Path

# 設定輸出編碼
if sys.platform == "win32":
    import codecs
    sys.stdout = codecs.getwriter("utf-8")(sys.stdout.detach())

# 加入專案路徑
# __file__ 是 tests/test_announcement.py
# parent 是 tests/
# parent.parent 是 capital/ (專案根目錄)
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from capital.login import CapitalLogin
from dotenv import load_dotenv

def test_announcement_registration():
    """測試公告註冊功能"""

    print("=" * 80)
    print("測試公告註冊功能")
    print("=" * 80)

    print("\n根據群益官方文件要求：")
    print("1. 登入前必須先註冊 OnReplyMessage 事件")
    print("2. OnReplyMessage 必須回傳 -1 作為確認碼")
    print("3. 未註冊會導致錯誤 SK_WARNING_REGISTER_REPLYLIB_ONREPLYMESSAGE_FIRST (2017)")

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
    print("\n" + "=" * 80)
    print("[步驟 1] 建立登入物件")
    print("=" * 80)
    try:
        login = CapitalLogin()
        print("✓ 登入物件建立成功")
    except Exception as e:
        print(f"✗ 建立失敗: {e}")
        return

    # 設定環境
    print("\n" + "=" * 80)
    print("[步驟 2] 設定連線環境")
    print("=" * 80)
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

    # 執行登入（這會觸發公告註冊檢查）
    print("\n" + "=" * 80)
    print("[步驟 3] 執行登入（測試公告註冊）")
    print("=" * 80)

    print("\n💡 提示：登入時系統會自動：")
    print("   1. 呼叫 _create_objects()")
    print("   2. 呼叫 _register_reply_events() ← 註冊公告")
    print("   3. 註冊 OnReplyMessage 事件並回傳 -1")
    print("   4. 執行 SKCenterLib_Login()")

    print("\n正在登入...\n")

    try:
        nCode, msg = login.login(user_id, password)

        print("\n" + "=" * 80)
        print("登入結果")
        print("=" * 80)

        print(f"\n錯誤代碼: {nCode}")
        print(f"訊息: {msg}")

        if nCode == 0:
            print("\n" + "=" * 80)
            print("✓✓✓ 測試成功！")
            print("=" * 80)
            print("\n登入成功，這表示：")
            print("✓ OnReplyMessage 事件已正確註冊")
            print("✓ OnReplyMessage 正確回傳 -1")
            print("✓ 系統通過公告檢查")
            print("✓ 註冊公告功能正常運作")

            print("\n在日誌中應該可以看到類似以下訊息：")
            print("  [INFO] 成功註冊 ReplyLib 事件處理器")
            print("  [INFO] OnReplyMessage: {user_id} - SKReplyLib_OnReplyMessage:Announcement callback.")

        elif nCode == 2017:  # SK_WARNING_REGISTER_REPLYLIB_ONREPLYMESSAGE_FIRST
            print("\n" + "=" * 80)
            print("✗✗✗ 測試失敗！")
            print("=" * 80)
            print("\n錯誤 2017: SK_WARNING_REGISTER_REPLYLIB_ONREPLYMESSAGE_FIRST")
            print("這表示：OnReplyMessage 事件未正確註冊")

            print("\n這不應該發生！請檢查：")
            print("1. src/capital/login.py 是否被修改")
            print("2. _register_reply_events() 是否正確執行")
            print("3. OnReplyMessage 是否回傳 -1")

            print("\n參考文件：docs/announcement_registration.md")

        else:
            print("\n登入失敗（其他原因）")
            print(f"錯誤代碼：{nCode}")

            if nCode == 602:
                print("\n這是憑證問題，請參考：docs/error_602_analysis.md")
            elif "LOGINSERVER_FAIL" in msg:
                print("\n這是連線問題，請參考：docs/login_error_analysis.md")
            else:
                print("\n請參考：docs/troubleshooting.md")

    except Exception as e:
        print(f"\n✗ 登入過程發生異常: {e}")
        import traceback
        traceback.print_exc()

    print("\n" + "=" * 80)
    print("測試完成")
    print("=" * 80)

if __name__ == "__main__":
    try:
        test_announcement_registration()
    except KeyboardInterrupt:
        print("\n\n程式已中斷")
    except Exception as e:
        print(f"\n發生錯誤: {e}")
        import traceback
        traceback.print_exc()
