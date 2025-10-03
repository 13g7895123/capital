#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
DLL 載入測試腳本
用於診斷 SKCOM.dll 載入問題
"""

import os
import sys
from pathlib import Path

# 設定輸出編碼為 UTF-8
if sys.platform == "win32":
    import codecs
    sys.stdout = codecs.getwriter("utf-8")(sys.stdout.detach())

print("=" * 60)
print("群益 API DLL 載入測試")
print("=" * 60)

# 測試 1: 檢查 Python 環境
print("\n[測試 1] Python 環境檢查")
print("-" * 60)
import platform
python_version = sys.version
python_arch = platform.architecture()[0]
python_impl = platform.python_implementation()

print(f"Python 版本: {python_version}")
print(f"Python 位元: {python_arch}")
print(f"Python 實作: {python_impl}")

# 測試 2: 檢查 DLL 檔案
print("\n[測試 2] DLL 檔案檢查")
print("-" * 60)

# __file__ 是 tests/test_dll.py
# parent 是 tests/
# parent.parent 是 capital/ (專案根目錄)
libs_dir = Path(__file__).parent.parent / "libs"
dll_files = [
    "SKCOM.dll",
    "Interop.SKCOMLib.dll",
    "SKProxyLIB.dll",
    "SKTradeLib.dll",
    "SKWebCALib.dll",
]

all_exists = True
for dll_name in dll_files:
    dll_path = libs_dir / dll_name
    exists = dll_path.exists()
    status = "✓" if exists else "✗"
    size = f"{dll_path.stat().st_size:,} bytes" if exists else "不存在"
    print(f"{status} {dll_name}: {size}")
    if not exists:
        all_exists = False

if not all_exists:
    print("\n警告: 部分 DLL 檔案不存在！")
    print("請將所有 DLL 檔案複製到 libs/ 目錄")
    print("\n建議執行:")
    print("cp CapitalAPI_2.13.57_PythonExample/CapitalAPI_2.13.57_PythonExample/SKDLLPythonTester/libs/* capital/libs/")

# 測試 3: 檢查相依套件
print("\n[測試 3] 相依套件檢查")
print("-" * 60)

required_packages = {
    "comtypes": "COM 元件操作",
    "dotenv": "環境變數處理",
    "yaml": "YAML 設定檔處理",
}

for package, description in required_packages.items():
    try:
        __import__(package)
        print(f"✓ {package}: 已安裝 ({description})")
    except ImportError:
        print(f"✗ {package}: 未安裝 ({description})")

# 測試 4: 嘗試載入 COM 元件
print("\n[測試 4] COM 元件載入測試")
print("-" * 60)

dll_path = libs_dir / "SKCOM.dll"

if not dll_path.exists():
    print(f"✗ 錯誤: 找不到 {dll_path}")
    print("\n請確認:")
    print("1. SKCOM.dll 檔案存在於 libs/ 目錄")
    print("2. 所有相依的 DLL 檔案也都在 libs/ 目錄")
    sys.exit(1)

try:
    # 將 DLL 目錄加入系統路徑
    dll_dir = str(libs_dir.absolute())
    if dll_dir not in sys.path:
        sys.path.insert(0, dll_dir)

    # 設定 DLL 搜尋路徑
    if hasattr(os, 'add_dll_directory'):
        os.add_dll_directory(dll_dir)

    print(f"DLL 路徑: {dll_path}")
    print(f"DLL 目錄: {dll_dir}")

    import comtypes.client
    print("\n正在載入 COM 元件...")
    comtypes.client.GetModule(str(dll_path))
    print("✓ COM 元件載入成功")

except Exception as e:
    print(f"✗ COM 元件載入失敗: {e}")
    print("\n可能的原因:")
    print("1. Python 位元版本與 DLL 不符")
    print(f"   - 您的 Python 是 {python_arch}")
    print("   - 請使用對應版本的 DLL (x64 或 x86)")
    print("\n2. 缺少 Visual C++ Redistributable")
    print("   - 下載: https://aka.ms/vs/17/release/vc_redist.x64.exe")
    print("\n3. DLL 檔案損壞或版本不相容")
    sys.exit(1)

# 測試 5: 檢查生成的模組
print("\n[測試 5] SKCOMLib 模組檢查")
print("-" * 60)

try:
    import comtypes.gen.SKCOMLib as sk
    print("✓ SKCOMLib 模組已生成")

    # 列出可用的類別
    print("\n可用的 COM 類別:")
    classes = [
        "SKCenterLib",
        "SKOrderLib",
        "SKReplyLib",
        "SKQuoteLib",
    ]

    for cls_name in classes:
        if hasattr(sk, cls_name):
            print(f"  ✓ {cls_name}")
        else:
            print(f"  ✗ {cls_name} (未找到)")

except ImportError as e:
    print(f"✗ SKCOMLib 模組不存在: {e}")
    print("\n建議:")
    print("1. 清除 comtypes 快取")
    print("2. 重新執行此測試腳本")
    sys.exit(1)

# 測試 6: 嘗試建立 API 物件
print("\n[測試 6] API 物件建立測試")
print("-" * 60)

try:
    import comtypes.gen.SKCOMLib as sk

    m_pSKCenter = comtypes.client.CreateObject(
        sk.SKCenterLib,
        interface=sk.ISKCenterLib
    )
    print("✓ SKCenterLib 物件建立成功")

    # 取得版本資訊
    version = m_pSKCenter.SKCenterLib_GetSKAPIVersionAndBit("test")
    print(f"  API 版本: {version}")

    m_pSKOrder = comtypes.client.CreateObject(
        sk.SKOrderLib,
        interface=sk.ISKOrderLib
    )
    print("✓ SKOrderLib 物件建立成功")

    m_pSKReply = comtypes.client.CreateObject(
        sk.SKReplyLib,
        interface=sk.ISKReplyLib
    )
    print("✓ SKReplyLib 物件建立成功")

except Exception as e:
    print(f"✗ API 物件建立失敗: {e}")
    sys.exit(1)

# 全部測試通過
print("\n" + "=" * 60)
print("✓ 所有測試通過！")
print("=" * 60)
print("\n環境設定正確，可以開始使用群益 API")
print("\n下一步:")
print("1. 設定 .env 檔案中的帳號密碼")
print("2. 執行 python main.py 進行登入測試")
