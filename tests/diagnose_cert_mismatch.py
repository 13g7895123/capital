#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
憑證與帳號配對診斷工具

用於診斷憑證身分與登入帳號是否匹配
"""

import os
import sys
import subprocess
from pathlib import Path
from dotenv import load_dotenv

# 設定輸出編碼為 UTF-8 (Windows)
if sys.platform == "win32":
    import codecs
    sys.stdout = codecs.getwriter("utf-8")(sys.stdout.detach())
    sys.stderr = codecs.getwriter("utf-8")(sys.stderr.detach())

print("=" * 80)
print("憑證與帳號配對診斷工具")
print("=" * 80)

# 讀取環境變數
load_dotenv()
user_id = os.getenv('CAPITAL_USER_ID')

if not user_id:
    print("\n✗ 錯誤：環境變數 CAPITAL_USER_ID 未設定")
    print("請確認 .env 檔案存在且包含 CAPITAL_USER_ID")
    sys.exit(1)

print(f"\n您的登入帳號: {user_id}")

# 查詢所有憑證
print("\n" + "=" * 80)
print("正在查詢 Windows 憑證儲存區中的所有憑證...")
print("=" * 80)

try:
    ps_command = '''
    Get-ChildItem -Path Cert:\\CurrentUser\\My |
    Format-List Subject, Issuer, NotBefore, NotAfter, Thumbprint
    '''

    result = subprocess.run(
        ["powershell", "-Command", ps_command],
        capture_output=True,
        text=True,
        encoding='cp950',
        errors='ignore'
    )

    if result.stdout and result.stdout.strip():
        print("\n找到以下憑證:")
        print("-" * 80)
        print(result.stdout)
    else:
        print("\n✗ 未找到任何憑證")
        print("這不正常！請確認憑證是否真的安裝在「個人」→「憑證」中")

except Exception as e:
    print(f"\n✗ 查詢失敗: {e}")

# 診斷分析
print("\n" + "=" * 80)
print("診斷分析")
print("=" * 80)

print("\n❓ 問題：為什麼憑證存在且未過期，但仍出現錯誤 602？")

print("\n可能的原因：")

print("\n1️⃣ 憑證身分與登入帳號不符")
print("   - 您的登入帳號: " + user_id)
print("   - 從上方憑證資訊中查找 CN (Common Name)")
print("   - 範例: CN=R124443566 表示憑證身分為 R124443566")
print("   - 如果憑證 CN 與登入帳號不同，會導致錯誤 602")

print("\n   解決方法：")
print("   A. 確認您使用的是正確的登入帳號")
print("   B. 或者申請與登入帳號對應的憑證")

print("\n2️⃣ 憑證類型不正確")
print("   - 群益 API 需要「AP軟體憑證」")
print("   - 不是「電子交易憑證」或其他類型")
print("   - 檢查憑證的 OU (Organizational Unit) 欄位")
print("   - 應該包含 'The Capital Group' 或類似資訊")

print("\n   解決方法：")
print("   前往群益網站的「憑證專區」→「AP軟體憑證」申請正確的憑證")

print("\n3️⃣ 有多張憑證造成系統選擇錯誤")
print("   - 如果上方顯示多張憑證，系統可能選錯")
print("   - 建議刪除所有過期或不相關的憑證")
print("   - 只保留一張正確的憑證")

print("\n   解決方法：")
print("   1. 開啟 certmgr.msc")
print("   2. 刪除過期或不需要的憑證")
print("   3. 只保留與您登入帳號對應的有效憑證")

print("\n4️⃣ 憑證密碼保護設定問題")
print("   - 部分憑證在安裝時設定了密碼保護")
print("   - API 存取憑證時可能被阻擋")

print("\n   解決方法：")
print("   重新安裝憑證，確保不設定密碼保護")

# 提供詳細檢查步驟
print("\n" + "=" * 80)
print("詳細檢查步驟")
print("=" * 80)

print("\n▶ 步驟 1: 確認憑證身分")
print("  1. 查看上方查詢結果")
print("  2. 找到 Subject 欄位中的 CN= 部分")
print("  3. 比對 CN 值與您的登入帳號")
print(f"  4. 您的登入帳號是: {user_id}")
print("  5. CN 值應該相同或相關")

print("\n▶ 步驟 2: 確認憑證類型")
print("  1. 查看 Subject 欄位中的 OU= 部分")
print("  2. 應該包含 'The Capital Group' 或 'RA-TheCapital'")
print("  3. 確認 Issuer 包含 'TaiCA' 或 'TAIWAN-CA'")

print("\n▶ 步驟 3: 確認憑證唯一性")
print("  1. 如果上方顯示多張憑證")
print("  2. 檢查每張憑證的 NotAfter（到期日）")
print("  3. 刪除過期的憑證")
print("  4. 刪除與群益無關的憑證")

print("\n▶ 步驟 4: 測試不同帳號（如果您有多個帳號）")
print(f"  1. 目前使用帳號: {user_id}")
print("  2. 如果您有其他群益帳號，嘗試使用憑證 CN 中的帳號")
print("  3. 修改 .env 中的 CAPITAL_USER_ID")

# 建議操作
print("\n" + "=" * 80)
print("建議操作")
print("=" * 80)

print("\n基於上方憑證資訊，建議您：")

print("\n選項 A: 如果憑證 CN 與您的帳號不符")
print("  → 聯繫群益客服 (02) 2700-8899")
print("  → 確認應該使用哪個帳號")
print("  → 或申請與您帳號對應的憑證")

print("\n選項 B: 如果憑證 CN 其實就是您的另一個帳號")
print("  → 修改 .env 檔案中的 CAPITAL_USER_ID")
print("  → 使用憑證 CN 中的帳號進行登入")

print("\n選項 C: 如果有多張憑證")
print("  → 開啟 certmgr.msc")
print("  → 刪除不需要的憑證")
print("  → 重新測試")

print("\n選項 D: 重新申請正確的憑證")
print("  1. 刪除現有的不正確憑證")
print("  2. 前往群益網站")
print("  3. 使用您的登入帳號申請 AP軟體憑證")
print("  4. 確保憑證身分與登入帳號一致")

print("\n" + "=" * 80)
print("需要協助")
print("=" * 80)

print("\n群益客服")
print("  電話: (02) 2700-8899")
print("  服務時間: 週一至週五 08:30-17:00")
print("\n請準備好以下資訊再撥打：")
print(f"  - 您的登入帳號: {user_id}")
print("  - 憑證 CN (從上方查詢結果)")
print("  - 錯誤訊息: 登入失敗 602")

print("\n" + "=" * 80)
