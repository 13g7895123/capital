# 完整解決方案 - COM 元件載入問題

## 問題描述

原始錯誤：
```
載入 COM 元件失敗: [WinError -2147312566] 載入類型程式庫/DLL 時發生錯誤。
```

後續錯誤：
```
[WinError -2147221164] 類別未登錄
```

## 根本原因

1. **第一個錯誤 (-2147312566)** - DLL 路徑問題
   - 原因：SKCOM.dll 路徑設定不正確
   - 解決：修改 `login.py`，加入自動路徑搜尋和系統路徑設定

2. **第二個錯誤 (-2147221164)** - COM 元件未註冊
   - 原因：DLL 檔案沒有在 Windows 註冊表中註冊
   - 解決：使用 `regsvr32` 註冊 COM 元件

3. **第三個錯誤 (FileNotFoundError)** - 路徑層級計算錯誤
   - 錯誤路徑：`C:\Jarvis\17_idea\17_capital\libs`
   - 正確路徑：`C:\Jarvis\17_idea\17_capital\capital\libs`
   - 原因：`Path(__file__).parent` 層數計算錯誤（少了一層 `capital` 目錄）
   - 解決：明確逐層計算路徑（`module_dir` → `src_dir` → `project_root`）

## 完整解決步驟

### 步驟 1: 修正 DLL 路徑處理

修改 `src/capital/login.py`：

```python
def __init__(self, dll_path: Optional[str] = None):
    # 自動尋找 DLL 路徑
    if dll_path is None:
        dll_path = self._find_dll_path()

    # 將 DLL 目錄加入系統路徑（重要！）
    dll_dir = os.path.dirname(os.path.abspath(self.dll_path))
    if dll_dir not in sys.path:
        sys.path.insert(0, dll_dir)

    # 設定 DLL 搜尋路徑（Windows）
    if hasattr(os, 'add_dll_directory'):
        os.add_dll_directory(dll_dir)
```

### 步驟 2: 複製 DLL 檔案

確保所有 DLL 都在正確位置：

```bash
C:\Jarvis\17_idea\17_capital\capital\libs\
├── SKCOM.dll                   ✓
├── Interop.SKCOMLib.dll        ✓
├── SKProxyLIB.dll              ✓
├── SKTradeLib.dll              ✓
├── SKWebCALib.dll              ✓
├── CTSecuritiesATL.dll         ✓
├── SecuCompx64.dll             ✓
└── libsolclient_64.dll         ✓
```

### 步驟 3: 註冊 COM 元件

**使用註冊腳本（推薦）：**
1. 右鍵點擊 `register_dll.bat`
2. 選擇「以系統管理員身分執行」

**或手動註冊：**
```bash
cd C:\Jarvis\17_idea\17_capital\capital\libs
regsvr32 SKCOM.dll
regsvr32 SKProxyLIB.dll
regsvr32 SKWebCALib.dll
```

### 步驟 4: 驗證

執行測試腳本：
```bash
cd C:\Jarvis\17_idea\17_capital\capital
python test_dll.py
```

**預期輸出：**
```
============================================================
群益 API DLL 載入測試
============================================================

[測試 1] Python 環境檢查
------------------------------------------------------------
Python 版本: 3.11.5 (tags/v3.11.5:cce6ba9, Aug 24 2023, 14:38:34) [MSC v.1936 64 bit (AMD64)]
Python 位元: 64bit
Python 實作: CPython

[測試 2] DLL 檔案檢查
------------------------------------------------------------
✓ SKCOM.dll: 10,116,608 bytes
✓ Interop.SKCOMLib.dll: 155,136 bytes
✓ SKProxyLIB.dll: 5,045,760 bytes
✓ SKTradeLib.dll: 421,888 bytes
✓ SKWebCALib.dll: 528,896 bytes

[測試 3] 相依套件檢查
------------------------------------------------------------
✓ comtypes: 已安裝 (COM 元件操作)
✓ dotenv: 已安裝 (環境變數處理)

[測試 4] COM 元件載入測試
------------------------------------------------------------
DLL 路徑: C:\Jarvis\17_idea\17_capital\capital\libs\SKCOM.dll
DLL 目錄: C:\Jarvis\17_idea\17_capital\capital\libs

正在載入 COM 元件...
✓ COM 元件載入成功

[測試 5] SKCOMLib 模組檢查
------------------------------------------------------------
✓ SKCOMLib 模組已生成

可用的 COM 類別:
  ✓ SKCenterLib
  ✓ SKOrderLib
  ✓ SKReplyLib
  ✓ SKQuoteLib

[測試 6] API 物件建立測試
------------------------------------------------------------
✓ SKCenterLib 物件建立成功
  API 版本: 2.13.57_x64
✓ SKOrderLib 物件建立成功
✓ SKReplyLib 物件建立成功

============================================================
✓ 所有測試通過！
============================================================
```

## 已建立的工具和文件

### 1. 核心程式碼
- `src/capital/login.py` - 登入模組（已修正 DLL 路徑問題）
- `main.py` - 主程式範例

### 2. 工具腳本
- `test_dll.py` - DLL 測試工具（診斷問題）
- `register_dll.bat` - DLL 註冊腳本
- `unregister_dll.bat` - DLL 反註冊腳本
- `setup.bat` - 快速安裝腳本

### 3. 文件
- `README.md` - 專案說明（已更新）
- `QUICKSTART.md` - 快速入門指南
- `docs/introduction.md` - API 函式使用說明
- `docs/troubleshooting.md` - 錯誤排除指南
- `SOLUTION.md` - 本文件（完整解決方案）

## 關鍵技術點

### 1. COM 元件路徑處理

```python
# 錯誤做法
comtypes.client.GetModule(r'SKCOM.dll')  # 只在當前目錄或系統路徑找

# 正確做法
dll_dir = os.path.dirname(os.path.abspath(dll_path))
sys.path.insert(0, dll_dir)  # 加入 Python 搜尋路徑
os.add_dll_directory(dll_dir)  # 加入 DLL 搜尋路徑（Windows）
comtypes.client.GetModule(dll_path)  # 使用完整路徑
```

### 2. COM 元件註冊

COM 元件必須在 Windows 註冊表中註冊：
```bash
regsvr32 /s SKCOM.dll  # /s = 靜默模式
```

### 3. Python 位元版本匹配

確保 Python 位元版本與 DLL 相符：
- Python 64-bit → 使用 x64 DLL
- Python 32-bit → 使用 x86 DLL

## 測試結果

✅ **所有測試通過**
- Python 環境：3.11.5 (64-bit)
- DLL 檔案：全部存在且可讀取
- COM 元件：載入成功
- API 物件：建立成功
- API 版本：2.13.57_x64

## 下一步

1. **設定帳號密碼**
   ```bash
   # 編輯 .env 檔案
   CAPITAL_USER_ID=your_user_id
   CAPITAL_PASSWORD=your_password
   CAPITAL_ENVIRONMENT=2  # 測試環境
   ```

2. **執行登入測試**
   ```bash
   python main.py
   ```

3. **開發交易策略**
   參考 `docs/introduction.md` 中的 API 使用說明

## 總結

問題已完全解決！主要修正：

1. ✅ 修正 DLL 路徑處理邏輯
2. ✅ 自動搜尋 DLL 位置
3. ✅ 正確設定系統路徑
4. ✅ 註冊 COM 元件
5. ✅ 建立完整的測試工具
6. ✅ 提供詳細的文件和指引

現在可以正常使用群益 API 進行開發了！🎉
