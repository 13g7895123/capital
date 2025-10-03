#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
憑證檢查工具

用於檢查 Windows 憑證儲存區中的群益憑證
"""

import os
import sys
import subprocess
from pathlib import Path
from datetime import datetime

# 設定輸出編碼為 UTF-8 (Windows)
if sys.platform == "win32":
    import codecs
    sys.stdout = codecs.getwriter("utf-8")(sys.stdout.detach())
    sys.stderr = codecs.getwriter("utf-8")(sys.stderr.detach())

print("=" * 70)
print("群益憑證檢查工具")
print("=" * 70)

print("\n本工具將協助您：")
print("1. 檢查 Windows 憑證儲存區")
print("2. 尋找群益相關憑證")
print("3. 驗證憑證有效期限")
print("4. 提供憑證問題解決建議")

# 方法 1: 使用 PowerShell 檢查憑證
print("\n" + "=" * 70)
print("[方法 1] 使用 PowerShell 檢查憑證")
print("=" * 70)

print("\n正在查詢 Windows 憑證儲存區...")

try:
    # 執行 PowerShell 指令查詢憑證
    ps_command = '''
    Get-ChildItem -Path Cert:\\CurrentUser\\My |
    Where-Object { $_.Subject -like "*capital*" -or $_.Issuer -like "*capital*" } |
    Format-List Subject, Issuer, NotBefore, NotAfter, Thumbprint
    '''

    result = subprocess.run(
        ["powershell", "-Command", ps_command],
        capture_output=True,
        text=True,
        encoding='cp950',  # Windows 繁體中文編碼
        errors='ignore'
    )

    if result.stdout and result.stdout.strip():
        print("\n✓ 找到群益相關憑證:")
        print("-" * 70)
        print(result.stdout)

        # 檢查憑證是否過期
        print("\n💡 請確認上方憑證的有效期限 (NotAfter)")
        print("   - 如果 NotAfter 日期已過，憑證已過期")
        print("   - 如果 NotAfter 日期未到，憑證有效")

    else:
        print("\n✗ 未找到群益相關憑證")
        print("\n可能的原因：")
        print("1. 憑證尚未安裝")
        print("2. 憑證在其他憑證儲存區")
        print("3. 憑證主體名稱不包含 'capital'")
        print("\n建議：使用下方「方法 2」手動檢查")

except Exception as e:
    print(f"\n✗ PowerShell 查詢失敗: {e}")
    print("建議：使用下方「方法 2」手動檢查")

# 方法 2: 手動檢查說明
print("\n" + "=" * 70)
print("[方法 2] 手動檢查憑證")
print("=" * 70)

print("\n請按照以下步驟手動檢查：")
print("\n步驟 1: 開啟憑證管理員")
print("  1. 按 Windows + R")
print("  2. 輸入: certmgr.msc")
print("  3. 按 Enter")

print("\n步驟 2: 查看憑證")
print("  1. 展開左側「個人」")
print("  2. 點選「憑證」")
print("  3. 在右側清單中尋找群益相關憑證")

print("\n步驟 3: 檢查憑證詳細資訊")
print("  1. 雙擊憑證")
print("  2. 查看「一般」標籤")
print("  3. 確認以下資訊：")
print("     - 發行給: 應該包含您的身分證字號或帳號")
print("     - 發行者: 應該是群益證券相關單位")
print("     - 有效期間: 確認未過期")

print("\n步驟 4: 憑證狀態判斷")
print("  ✓ 憑證正常: 顯示「此憑證沒有問題」")
print("  ✗ 憑證過期: 顯示「此憑證已過期或尚未生效」")
print("  ✗ 憑證無效: 顯示其他警告訊息")

# 方法 3: 使用 API 測試憑證
print("\n" + "=" * 70)
print("[方法 3] 使用 API 測試憑證讀取")
print("=" * 70)

print("\n此方法需要先成功登入群益 API")

# 加入專案路徑
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

try:
    from dotenv import load_dotenv
    from capital.login import CapitalLogin

    load_dotenv()

    user_id = os.getenv('CAPITAL_USER_ID')
    password = os.getenv('CAPITAL_PASSWORD')
    environment = int(os.getenv('CAPITAL_ENVIRONMENT', 0))

    if not user_id or not password:
        print("\n⚠️  環境變數未設定，跳過 API 測試")
        print("   如需測試，請設定 .env 檔案")
    else:
        print(f"\n帳號: {user_id}")
        print(f"環境: {'正式' if environment == 0 else '測試'}")

        response = input("\n是否要執行 API 測試? (y/N): ")

        if response.lower() == 'y':
            print("\n正在建立連線...")

            try:
                login = CapitalLogin()

                # 設定環境
                nCode, msg = login.set_authority(environment)
                if nCode != 0:
                    print(f"✗ 設定環境失敗: {msg}")
                else:
                    print("✓ 設定環境成功")

                    # 嘗試登入
                    print("\n正在登入...")
                    nCode, msg = login.login(user_id, password)

                    if nCode == 0:
                        print("✓ 登入成功")

                        # 測試讀取憑證
                        print("\n正在讀取憑證...")
                        nCode, msg = login.read_cert()

                        if nCode == 0:
                            print("\n" + "=" * 70)
                            print("✓✓✓ 憑證讀取成功！")
                            print("=" * 70)
                            print("\n您的憑證已正確安裝且有效")
                            print("可以正常進行下單等需要憑證的操作")

                        elif nCode == 602:
                            print("\n" + "=" * 70)
                            print("✗✗✗ 錯誤 602: 憑證問題")
                            print("=" * 70)
                            print("\n憑證未正確安裝或已過期")
                            print("\n解決方案:")
                            print("1. 前往群益金融網站申請/展延憑證")
                            print("2. 下載並執行憑證精靈 (RAWinApp)")
                            print("3. 使用身分證字號 + 密碼安裝憑證")
                            print("\n詳細步驟請參考: docs/fix_602_step_by_step.md")
                        else:
                            print(f"\n✗ 讀取憑證失敗: {msg}")
                            print(f"錯誤代碼: {nCode}")

                    elif nCode == 602:
                        print("\n" + "=" * 70)
                        print("✗✗✗ 登入失敗: 錯誤 602")
                        print("=" * 70)
                        print("\n此錯誤表示憑證問題（雙因子驗證失敗）")
                        print("登入時系統會自動檢查憑證，您的憑證未通過驗證")
                        print("\n請參考上方「方法 1」和「方法 2」檢查憑證狀態")

                    else:
                        print(f"\n✗ 登入失敗: {msg}")
                        print(f"錯誤代碼: {nCode}")

            except Exception as e:
                print(f"\n✗ 執行失敗: {e}")
                import traceback
                traceback.print_exc()

except ImportError as e:
    print(f"\n⚠️  無法載入必要模組: {e}")
    print("   請確認專案環境已正確設定")

# 總結建議
print("\n" + "=" * 70)
print("總結與建議")
print("=" * 70)

print("\n如何判斷憑證狀態：")
print("\n1️⃣ 憑證未安裝")
print("   症狀: PowerShell 查詢無結果，certmgr.msc 找不到憑證")
print("   解決: 申請並安裝憑證")
print("   參考: docs/error_602_analysis.md")

print("\n2️⃣ 憑證已過期")
print("   症狀: PowerShell 顯示 NotAfter 已過，certmgr.msc 顯示過期")
print("   解決: 展延憑證")
print("   參考: docs/fix_602_step_by_step.md")

print("\n3️⃣ 憑證正常但仍出現錯誤 602")
print("   可能原因:")
print("   - 憑證與登入帳號不符")
print("   - 多張憑證造成混淆")
print("   - 憑證未安裝在正確位置")
print("   解決: 刪除多餘憑證，重新安裝正確的憑證")

print("\n4️⃣ 憑證完全正常")
print("   症狀: PowerShell 查到憑證且未過期，API 測試成功")
print("   結果: 可以正常使用所有功能")

print("\n" + "=" * 70)
print("需要協助?")
print("=" * 70)
print("\n群益客服")
print("  電話: (02) 2700-8899")
print("  服務時間: 週一至週五 08:30-17:00")

print("\n相關文件")
print("  - docs/error_602_analysis.md - 錯誤 602 完整分析")
print("  - docs/fix_602_step_by_step.md - 憑證問題解決步驟")
print("  - docs/troubleshooting.md - 完整錯誤排除指南")

print("\n" + "=" * 70)
