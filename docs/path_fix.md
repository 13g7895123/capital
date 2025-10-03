# DLL 路徑問題修正說明

## 問題 3：FileNotFoundError

### 錯誤訊息
```
FileNotFoundError: [WinError 2] 系統找不到指定的檔案。: 'C:\\Jarvis\\17_idea\\17_capital\\libs'
```

### 問題分析

**錯誤路徑：** `C:\Jarvis\17_idea\17_capital\libs`
**正確路徑：** `C:\Jarvis\17_idea\17_capital\capital\libs`

少了一層 `capital` 目錄！

### 根本原因

在 `src/capital/login.py` 的 `_find_dll_path()` 函式中，路徑計算錯誤。

**檔案結構：**
```
C:\Jarvis\17_idea\17_capital\
└── capital/                          # 專案根目錄
    ├── src/
    │   └── capital/
    │       └── login.py              # __file__ 位置
    └── libs/                         # DLL 所在目錄
        └── SKCOM.dll
```

**從 login.py 的位置：**
- `Path(__file__)` = `capital/src/capital/login.py`
- `Path(__file__).parent` = `capital/src/capital/` (1層)
- `Path(__file__).parent.parent` = `capital/src/` (2層)
- `Path(__file__).parent.parent.parent` = `capital/` (3層) ✅ **專案根目錄**

**原始錯誤程式碼：**
```python
current_dir = Path(__file__).parent
project_root = current_dir.parent.parent.parent  # 錯誤：計算了 4 層
```

這會導致：
- `project_root` = `C:\Jarvis\17_idea\17_capital\` (往上 4 層，錯誤！)
- `project_root / "libs"` = `C:\Jarvis\17_idea\17_capital\libs` ❌

### 修正方案

**修正後的程式碼：**
```python
def _find_dll_path(self) -> str:
    # __file__ 是 capital/src/capital/login.py
    current_file = Path(__file__).absolute()

    # 往上到 src/capital 目錄 (1層)
    module_dir = current_file.parent

    # 往上到 src 目錄 (2層)
    src_dir = module_dir.parent

    # 往上到 capital 專案根目錄 (3層)
    project_root = src_dir.parent

    # 正確的 DLL 路徑
    dll_path = project_root / "libs" / "SKCOM.dll"
    # = C:\Jarvis\17_idea\17_capital\capital\libs\SKCOM.dll ✅
```

### 路徑計算邏輯

```python
# 清楚的層級計算
current_file = Path(__file__).absolute()
# C:\Jarvis\17_idea\17_capital\capital\src\capital\login.py

module_dir = current_file.parent
# C:\Jarvis\17_idea\17_capital\capital\src\capital

src_dir = module_dir.parent
# C:\Jarvis\17_idea\17_capital\capital\src

project_root = src_dir.parent
# C:\Jarvis\17_idea\17_capital\capital  ✅

libs_dir = project_root / "libs"
# C:\Jarvis\17_idea\17_capital\capital\libs  ✅
```

### 驗證修正

執行測試：
```bash
cd capital
python test_dll.py
```

**預期輸出：**
```
[測試 4] COM 元件載入測試
------------------------------------------------------------
DLL 路徑: C:\Jarvis\17_idea\17_capital\capital\libs\SKCOM.dll  ✅
DLL 目錄: C:\Jarvis\17_idea\17_capital\capital\libs  ✅

正在載入 COM 元件...
✓ COM 元件載入成功
```

### 修正檔案

已修正的檔案：
- `src/capital/login.py` - `_find_dll_path()` 函式

### 測試結果

✅ **所有測試通過**
```
✓ DLL 路徑正確
✓ COM 元件載入成功
✓ API 物件建立成功
✓ API 版本: 2.13.57_x64
```

### 關鍵要點

1. **路徑計算要清楚明確**
   - 使用有意義的變數名（`module_dir`, `src_dir`, `project_root`）
   - 逐層計算而非一次跳多層

2. **加入除錯訊息**
   - 使用 `logger.debug()` 顯示每一層的路徑
   - 方便診斷路徑問題

3. **專案結構一致性**
   ```
   capital/              # 專案根目錄
   ├── src/capital/      # 程式碼目錄
   └── libs/             # DLL 目錄
   ```

### 總結

**問題：** DLL 路徑少了一層 `capital` 目錄
**原因：** `Path(__file__).parent` 層數計算錯誤
**解決：** 明確逐層計算路徑，加入除錯訊息
**結果：** ✅ 所有測試通過，路徑正確

---

## 相關文件

- [SOLUTION.md](../SOLUTION.md) - COM 元件問題完整解決方案
- [troubleshooting.md](troubleshooting.md) - 錯誤排除指南
- [QUICKSTART.md](../QUICKSTART.md) - 快速入門指南
