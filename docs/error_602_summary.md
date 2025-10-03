# 錯誤 602 快速解決指南

## 錯誤訊息
```
ERROR - 登入失敗: 602
```

---

## 一句話說明

**錯誤 602 = 雙因子登入失敗 = 憑證未安裝或已過期**

---

## 官方定義

根據群益「策略王COM元件使用說明_PythonExampleV2\3.登入.docx」：

| 代碼 | 說明 | 處理方式 |
|------|------|----------|
| 602 | 雙因子登入失敗 | 請確認是否安裝登入ID有效憑證 |

> **出現602錯誤 -> 代表憑證可能過期或是未安裝憑證**
> （測試畫面情境：SUB*****憑證過期未更新、電腦沒有憑證的時候）

---

## 快速診斷（3步驟）

### 步驟 1：檢查憑證是否存在
```bash
# Windows 憑證管理員
certmgr.msc
```
- 展開「個人」→「憑證」
- 尋找群益證券相關憑證
- 確認憑證狀態

### 步驟 2：檢查憑證有效期
- 雙擊憑證查看詳細資訊
- 確認「有效期限」未過期
- 確認憑證路徑狀態為「正常」

### 步驟 3：測試憑證讀取
```python
python -c "from capital.login import CapitalLogin; l=CapitalLogin(); l.set_authority(0); print(l.read_cert())"
```

**預期結果：**
- ✓ 成功：`(0, 'SK_SUCCESS')`
- ✗ 失敗：`(602, '...')` 或其他錯誤

---

## 快速解決（2種情況）

### 情況 A：沒有憑證 / 憑證過期

**解決方案：申請新憑證**

1. **前往群益金融網**
   - 網址：https://www.capital.com.tw/
   - 登入您的帳號

2. **進入憑證專區**
   - 點選「憑證專區」
   - 選擇「AP軟體憑證」

3. **申請憑證**
   - 點選「立即申請/展延」
   - 下載「憑證精靈 (RAWinApp)」

4. **執行憑證精靈**
   - 輸入「身分證字號」+ 「密碼」
   - 詳閱同意書並同意
   - 驗證身分（收取驗證碼）
   - 等待下載憑證（5-20秒）

5. **驗證安裝**
   - 點選「檢測憑證請按此」
   - 確認顯示「此電腦已安裝您的有效憑證」

### 情況 B：有憑證但仍報錯

**解決方案：清理多餘憑證**

1. 開啟憑證管理員（`certmgr.msc`）
2. 刪除所有過期或無效的群益憑證
3. 只保留最新的有效憑證
4. 重新測試登入

---

## 完整診斷腳本

建立 `diagnose_602.py`：

```python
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
sys.path.insert(0, str(Path(__file__).parent / "src"))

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
```

**使用方式：**
```bash
python diagnose_602.py
```

---

## 重要提醒

### 雙因子登入機制

從 **V2.13.35 版本**開始，群益 API 強制實施雙因子登入：

1. **第一因子**：帳號 + 密碼
2. **第二因子**：綁定的下單憑證

**沒有有效憑證 = 無法登入**

### 憑證有效期

- 群益憑證通常有效期 **1-3 年**
- 建議在到期前 **1 個月**更新
- 測試帳號憑證可能有不同的有效期

### 常見誤區

❌ **錯誤認知**：「我之前可以登入，現在突然不行了」
✓ **正確理解**：憑證可能已過期，需要更新

❌ **錯誤認知**：「我只是測試，不需要憑證吧？」
✓ **正確理解**：測試環境同樣需要憑證

---

## 相關文件

- **詳細分析**：[error_602_analysis.md](error_602_analysis.md)
- **快速參考**：[../ERRORS_QUICKREF.md](../ERRORS_QUICKREF.md)
- **完整排除**：[troubleshooting.md](troubleshooting.md)
- **環境設定**：[production_vs_test_env.md](production_vs_test_env.md)

---

## 聯繫協助

如果以上方法都無法解決：

**群益客服**
- 電話：(02) 2700-8899
- 線上客服：群益金融網

**提供資訊**
1. 錯誤訊息截圖
2. 憑證管理員截圖
3. 帳號資訊（不要提供密碼）
4. API 版本：2.13.57

---

**版本：** 2.13.57
**最後更新：** 2025-10-03
**文件來源：** 策略王COM元件使用說明_PythonExampleV2\3.登入.docx
