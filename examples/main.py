#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
群益 API 主程式
"""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv

# 設定輸出編碼為 UTF-8 (Windows)
if sys.platform == "win32":
    import codecs
    sys.stdout = codecs.getwriter("utf-8")(sys.stdout.detach())
    sys.stderr = codecs.getwriter("utf-8")(sys.stderr.detach())

# 將 src 目錄加入 Python 路徑
# __file__ 是 examples/main.py
# parent 是 examples/
# parent.parent 是 capital/ (專案根目錄)
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from capital.login import CapitalLogin


def main():
    """主程式"""
    print("=" * 60)
    print("群益 API 登入系統")
    print("=" * 60)

    # 載入環境變數
    load_dotenv()

    # 取得環境變數
    user_id = os.getenv('CAPITAL_USER_ID')
    password = os.getenv('CAPITAL_PASSWORD')
    environment = int(os.getenv('CAPITAL_ENVIRONMENT', 0))  # 預設使用正式環境

    # 檢查環境變數
    if not user_id or not password:
        print("\n錯誤: 請先設定環境變數")
        print("1. 複製 .env.example 為 .env")
        print("2. 在 .env 檔案中填入帳號密碼")
        return

    # 建立登入物件
    login = CapitalLogin()

    # 取得 API 版本
    version = login.get_api_version()
    print(f"\nAPI 版本: {version}")

    # 設定連線環境
    env_names = {
        0: "正式環境",
        1: "正式環境SGX",
        2: "測試環境",
        3: "測試環境SGX"
    }
    print(f"\n設定連線環境: {env_names.get(environment, '未知')}")
    nCode, msg = login.set_authority(environment)

    if nCode != 0:
        print(f"設定環境失敗: {msg}")
        return

    # 登入
    print(f"\n正在登入: {user_id}")
    nCode, msg = login.login(user_id, password)

    if nCode == 0:
        print(f"✓ 登入成功")

        # 初始化下單元件
        print("\n初始化下單元件...")
        nCode, msg = login.initialize_order()
        if nCode == 0:
            print(f"✓ {msg}")
        else:
            print(f"✗ {msg}")

        # 取得帳戶資料
        print("\n取得帳戶資料...")
        nCode, msg = login.get_user_account()
        if nCode == 0:
            print(f"✓ {msg}")
        else:
            print(f"✗ {msg}")

        # 讀取憑證
        print("\n讀取憑證...")
        nCode, msg = login.read_cert()
        if nCode == 0:
            print(f"✓ {msg}")
        else:
            print(f"✗ {msg}")

        # 連接回報主機
        print("\n連接回報主機...")
        nCode, msg = login.connect_reply()
        if nCode == 0:
            print(f"✓ {msg}")
        else:
            print(f"✗ {msg}")

        print("\n" + "=" * 60)
        print("系統初始化完成")
        print("=" * 60)

    else:
        print(f"✗ 登入失敗: {msg}")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n程式已中斷")
    except Exception as e:
        print(f"\n發生錯誤: {e}")
        import traceback
        traceback.print_exc()
