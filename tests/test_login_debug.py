#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
登入診斷測試腳本
"""

import os
import sys
import logging
from pathlib import Path
from dotenv import load_dotenv

# 設定輸出編碼為 UTF-8
if sys.platform == "win32":
    import codecs
    sys.stdout = codecs.getwriter("utf-8")(sys.stdout.detach())

# 設定詳細日誌
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

# 將 src 目錄加入 Python 路徑
# __file__ 是 tests/test_login_debug.py
# parent 是 tests/
# parent.parent 是 capital/ (專案根目錄)
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from capital.login import CapitalLogin

def main():
    print("=" * 60)
    print("群益 API 登入診斷測試")
    print("=" * 60)

    # 載入環境變數
    load_dotenv()

    user_id = os.getenv('CAPITAL_USER_ID')
    password = os.getenv('CAPITAL_PASSWORD')
    environment = int(os.getenv('CAPITAL_ENVIRONMENT', 0))  # 預設使用正式環境

    # 檢查環境變數
    print("\n[步驟 1] 檢查環境變數")
    print("-" * 60)
    if not user_id or not password:
        print("✗ 錯誤：環境變數未設定")
        print("\n請執行以下步驟：")
        print("1. 確認 .env 檔案存在")
        print("2. 編輯 .env 填入帳號密碼：")
        print("   CAPITAL_USER_ID=你的帳號")
        print("   CAPITAL_PASSWORD=你的密碼")
        print("   CAPITAL_ENVIRONMENT=0  # 0=正式, 2=測試")
        return

    print(f"✓ 帳號: {user_id}")
    print(f"✓ 密碼: {'*' * len(password)} ({len(password)} 字元)")
    print(f"✓ 環境: {environment}", end="")

    env_name = {
        0: "正式環境",
        1: "正式環境 SGX",
        2: "測試環境",
        3: "測試環境 SGX"
    }.get(environment, "未知環境")
    print(f" ({env_name})")

    # 建立登入物件
    print("\n[步驟 2] 建立登入物件")
    print("-" * 60)
    try:
        login = CapitalLogin()
        print("✓ 登入物件建立成功")
    except Exception as e:
        print(f"✗ 建立登入物件失敗: {e}")
        return

    # 取得 API 版本
    print("\n[步驟 3] 檢查 API 版本")
    print("-" * 60)
    try:
        version = login.get_api_version()
        print(f"✓ API 版本: {version}")
    except Exception as e:
        print(f"✗ 無法取得 API 版本: {e}")
        return

    # 設定連線環境
    print("\n[步驟 4] 設定連線環境")
    print("-" * 60)
    try:
        nCode, msg = login.set_authority(environment)
        if nCode == 0:
            print(f"✓ 設定環境成功: {msg}")
        else:
            print(f"✗ 設定環境失敗: {msg}")
            return
    except Exception as e:
        print(f"✗ 設定環境時發生錯誤: {e}")
        return

    # 嘗試登入
    print("\n[步驟 5] 嘗試登入")
    print("-" * 60)
    print(f"正在連接 {env_name}...")

    try:
        nCode, msg = login.login(user_id, password)

        if nCode == 0:
            print("\n" + "=" * 60)
            print("✓✓✓ 登入成功！✓✓✓")
            print("=" * 60)
            print("\n系統已準備就緒，可以進行交易操作。")

            # 繼續初始化其他元件
            print("\n[後續步驟] 初始化其他元件")
            print("-" * 60)

            # 初始化下單
            nCode, msg = login.initialize_order()
            if nCode == 0:
                print(f"✓ 初始化下單元件: {msg}")
            else:
                print(f"! 初始化下單元件: {msg}")

            # 取得帳戶
            nCode, msg = login.get_user_account()
            if nCode == 0:
                print(f"✓ 取得帳戶資料: {msg}")
            else:
                print(f"! 取得帳戶資料: {msg}")

            # 讀取憑證
            nCode, msg = login.read_cert()
            if nCode == 0:
                print(f"✓ 讀取憑證: {msg}")
            else:
                print(f"! 讀取憑證: {msg}")

            # 連接回報
            nCode, msg = login.connect_reply()
            if nCode == 0:
                print(f"✓ 連接回報主機: {msg}")
            else:
                print(f"! 連接回報主機: {msg}")

        else:
            print("\n" + "=" * 60)
            print("✗✗✗ 登入失敗 ✗✗✗")
            print("=" * 60)
            print(f"\n錯誤代碼: {nCode}")
            print(f"錯誤訊息: {msg}")

            # 提供診斷建議
            print("\n" + "=" * 60)
            print("診斷建議")
            print("=" * 60)

            if "LOGINSERVER_FAIL" in msg:
                print("\n【可能原因】")
                print("1. 帳號或密碼錯誤")
                print("2. 連線環境設定錯誤")
                print("3. 網路連線問題")
                print("4. 群益伺服器維護中")

                print("\n【解決步驟】")
                print("\n▶ 步驟 1：檢查帳號密碼")
                print("  - 開啟 .env 檔案")
                print("  - 確認帳號密碼正確無誤")
                print("  - 注意：密碼區分大小寫")
                print("  - 確認沒有多餘的空格")

                print("\n▶ 步驟 2：確認連線環境")
                print(f"  - 目前設定：{env_name}")
                if environment == 2:
                    print("  - 測試環境需要測試帳號")
                    print("  - 如果沒有測試帳號，請改用正式環境（CAPITAL_ENVIRONMENT=0）")
                else:
                    print("  - 正式環境使用正式帳號")

                print("\n▶ 步驟 3：檢查網路連線")
                print("  - 測試網路連線：ping api.capital.com.tw")
                print("  - 檢查防火牆設定")
                print("  - 如在公司網路，諮詢 IT 部門")

                print("\n▶ 步驟 4：聯繫客服")
                print("  - 如果以上都檢查過仍無法登入")
                print("  - 請聯繫群益客服確認：")
                print("    · 帳號狀態是否正常")
                print("    · 伺服器是否維護中")

            elif "REPLYLIB" in msg:
                print("\n【問題】事件處理器未註冊")
                print("  - 這通常已由系統自動處理")
                print("  - 如果看到此訊息，請回報問題")

            else:
                print(f"\n【未知錯誤】")
                print(f"  錯誤訊息: {msg}")
                print("\n建議：")
                print("  1. 查看詳細文件：docs/login_error_analysis.md")
                print("  2. 聯繫群益客服取得協助")

            print("\n" + "=" * 60)
            print("詳細文件")
            print("=" * 60)
            print("· docs/login_error_analysis.md - 登入錯誤完整分析")
            print("· docs/troubleshooting.md - 錯誤排除指南")
            print("· docs/login_warning_fix.md - 登入警告修正")

    except Exception as e:
        print(f"\n✗ 登入過程發生異常: {e}")
        import traceback
        print("\n詳細錯誤：")
        traceback.print_exc()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n程式已中斷")
    except Exception as e:
        print(f"\n發生錯誤: {e}")
        import traceback
        traceback.print_exc()
