"""
登入功能測試
"""

import sys
from pathlib import Path

# 將 src 目錄加入 Python 路徑
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from capital.login import CapitalLogin


def test_create_login_object():
    """測試建立登入物件"""
    login = CapitalLogin()
    assert login is not None
    assert login.is_logged_in is False


def test_get_api_version():
    """測試取得 API 版本"""
    login = CapitalLogin()
    version = login.get_api_version()
    assert version is not None
    assert len(version) > 0


def test_set_authority():
    """測試設定連線環境"""
    login = CapitalLogin()
    nCode, msg = login.set_authority(2)  # 測試環境
    assert nCode == 0
    assert msg is not None


if __name__ == "__main__":
    print("執行登入功能測試...")

    print("\n1. 測試建立登入物件")
    test_create_login_object()
    print("   ✓ 通過")

    print("\n2. 測試取得 API 版本")
    test_get_api_version()
    print("   ✓ 通過")

    print("\n3. 測試設定連線環境")
    test_set_authority()
    print("   ✓ 通過")

    print("\n所有測試通過！")
