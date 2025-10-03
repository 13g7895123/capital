"""
群益 API 登入模組
"""

import os
import sys
import comtypes.client
import logging
from typing import Optional, Tuple
from pathlib import Path

# 設定日誌
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class CapitalLogin:
    """群益 API 登入類別"""

    def __init__(self, dll_path: Optional[str] = None):
        """
        初始化登入物件

        Args:
            dll_path: SKCOM.dll 的路徑。如果為 None，會自動尋找專案中的 libs 目錄
        """
        self.m_pSKCenter = None
        self.m_pSKOrder = None
        self.m_pSKReply = None
        self.user_id = None
        self.is_logged_in = False

        # 自動尋找 DLL 路徑
        if dll_path is None:
            dll_path = self._find_dll_path()

        self.dll_path = dll_path
        logger.info(f"使用 DLL 路徑: {self.dll_path}")

        # 將 DLL 目錄加入系統路徑（重要！）
        dll_dir = os.path.dirname(os.path.abspath(self.dll_path))
        if dll_dir not in sys.path:
            sys.path.insert(0, dll_dir)

        # 設定 DLL 搜尋路徑（Windows）
        if hasattr(os, 'add_dll_directory'):
            os.add_dll_directory(dll_dir)

        # 載入 COM 元件
        try:
            comtypes.client.GetModule(self.dll_path)
            import comtypes.gen.SKCOMLib as sk
            self.sk = sk
            logger.info(f"成功載入 COM 元件: {self.dll_path}")
        except Exception as e:
            logger.error(f"載入 COM 元件失敗: {e}")
            logger.error(f"請確認 DLL 檔案存在於: {self.dll_path}")
            logger.error(f"或手動指定 DLL 路徑: CapitalLogin(dll_path='完整路徑')")
            raise

    def _find_dll_path(self) -> str:
        """
        自動尋找 SKCOM.dll 路徑

        Returns:
            DLL 的完整路徑
        """
        # 可能的路徑列表
        # __file__ 是 capital/src/capital/login.py
        current_file = Path(__file__).absolute()

        # 往上到 src/capital 目錄
        module_dir = current_file.parent

        # 往上到 src 目錄
        src_dir = module_dir.parent

        # 往上到 capital 專案根目錄
        project_root = src_dir.parent

        logger.debug(f"當前檔案: {current_file}")
        logger.debug(f"模組目錄: {module_dir}")
        logger.debug(f"src 目錄: {src_dir}")
        logger.debug(f"專案根目錄: {project_root}")

        possible_paths = [
            # 專案 libs 目錄（正確路徑）
            project_root / "libs" / "SKCOM.dll",
            # 當前模組目錄
            module_dir / "SKCOM.dll",
            # src 目錄
            src_dir / "SKCOM.dll",
            # 專案根目錄
            project_root / "SKCOM.dll",
        ]

        for path in possible_paths:
            logger.debug(f"檢查路徑: {path}")
            if path.exists():
                logger.info(f"找到 DLL: {path}")
                return str(path.absolute())

        # 如果都找不到，回傳預設路徑並給出建議
        default_path = str((project_root / "libs" / "SKCOM.dll").absolute())
        logger.warning(f"找不到 SKCOM.dll，將使用預設路徑: {default_path}")
        logger.warning(f"請將 SKCOM.dll 及相關 DLL 檔案放置於 libs 目錄")
        logger.warning(f"專案根目錄應該是: {project_root}")
        return default_path

    def _create_objects(self):
        """建立 API 物件"""
        try:
            self.m_pSKCenter = comtypes.client.CreateObject(
                self.sk.SKCenterLib,
                interface=self.sk.ISKCenterLib
            )
            self.m_pSKOrder = comtypes.client.CreateObject(
                self.sk.SKOrderLib,
                interface=self.sk.ISKOrderLib
            )
            self.m_pSKReply = comtypes.client.CreateObject(
                self.sk.SKReplyLib,
                interface=self.sk.ISKReplyLib
            )
            logger.info("成功建立 API 物件")

            # ⭐ 註冊公告事件（登入前的必要步驟）
            # 根據群益官方文件，登入前必須先註冊 OnReplyMessage 事件
            # 否則會收到錯誤：SK_WARNING_REGISTER_REPLYLIB_ONREPLYMESSAGE_FIRST (2017)
            # 詳見：docs/announcement_registration.md
            self._register_reply_events()
            self._register_order_events()

        except Exception as e:
            logger.error(f"建立 API 物件失敗: {e}")
            raise

    def _register_reply_events(self):
        """
        註冊 ReplyLib 事件處理器

        ⭐ 重要：這是登入前的必要步驟（註冊公告功能）

        根據群益官方文件要求：
        1. 登入前必須先註冊 OnReplyMessage 事件
        2. OnReplyMessage 必須回傳 -1 作為確認碼
        3. 未註冊會導致登入失敗 (錯誤 2017)

        參考文件：docs/announcement_registration.md
        """
        try:
            # 建立事件處理類別
            class SKReplyLibEvent:
                def __init__(self, parent):
                    self.parent = parent

                def OnReplyMessage(self, bstrUserID, bstrMessages):
                    """
                    公告訊息事件處理器（必要）

                    這是登入檢查的關鍵事件，系統會在登入前呼叫此函式
                    以確認事件處理器已正確註冊。

                    Args:
                        bstrUserID: 使用者ID
                        bstrMessages: 公告訊息

                    Returns:
                        必須回傳 -1 作為確認碼（官方要求）
                    """
                    logger.info(f"OnReplyMessage: {bstrUserID} - {bstrMessages}")
                    return -1  # ⭐ 必須回傳 -1（官方協議要求）

                def OnReplyClearMessage(self, bstrUserID):
                    """清除回報訊息事件"""
                    logger.info(f"OnReplyClearMessage: {bstrUserID}")

                def OnSolaceReplyConnection(self, bstrUserID, nErrorCode):
                    """Solace 回報連線事件"""
                    msg = self.parent.m_pSKCenter.SKCenterLib_GetReturnCodeMessage(nErrorCode)
                    logger.info(f"OnSolaceReplyConnection: {bstrUserID} - {msg}")

                def OnSolaceReplyDisconnect(self, bstrUserID, nErrorCode):
                    """Solace 回報斷線事件"""
                    msg = self.parent.m_pSKCenter.SKCenterLib_GetReturnCodeMessage(nErrorCode)
                    logger.info(f"OnSolaceReplyDisconnect: {bstrUserID} - {msg}")

                def OnComplete(self, bstrUserID):
                    """回報完成事件"""
                    logger.info(f"OnComplete: {bstrUserID} - 回報連線&資料正常")

                def OnNewData(self, bstrUserID, bstrData):
                    """新回報資料事件"""
                    logger.debug(f"OnNewData: {bstrUserID} - {bstrData}")

                def OnStrategyData(self, bstrUserID, bstrData):
                    """策略回報資料事件"""
                    logger.debug(f"OnStrategyData: {bstrUserID} - {bstrData}")

            # 註冊事件處理器
            self.SKReplyEvent = SKReplyLibEvent(self)
            self.SKReplyLibEventHandler = comtypes.client.GetEvents(
                self.m_pSKReply,
                self.SKReplyEvent
            )
            logger.info("成功註冊 ReplyLib 事件處理器")

        except Exception as e:
            logger.error(f"註冊 ReplyLib 事件處理器失敗: {e}")
            raise

    def _register_order_events(self):
        """註冊 OrderLib 事件處理器"""
        try:
            # 建立事件處理類別
            class SKOrderLibEvent:
                def __init__(self, parent):
                    self.parent = parent
                    self.accounts = {}  # 儲存帳號資訊

                def OnAccount(self, bstrLogInID, bstrAccountData):
                    """帳號資訊事件"""
                    logger.info(f"OnAccount: {bstrLogInID} - {bstrAccountData}")

                    # 解析帳號資料
                    values = bstrAccountData.split(',')
                    # broker ID (IB)4碼 + 帳號7碼
                    if len(values) >= 4:
                        account = values[1] + values[3]

                        if bstrLogInID not in self.accounts:
                            self.accounts[bstrLogInID] = []

                        if account not in self.accounts[bstrLogInID]:
                            self.accounts[bstrLogInID].append(account)
                            logger.info(f"新增帳號: {account}")

                def OnAsyncOrder(self, nThreadID, nCode, bstrMessage):
                    """非同步下單回報事件"""
                    logger.info(f"OnAsyncOrder: ThreadID={nThreadID}, Code={nCode}, Message={bstrMessage}")

                def OnOrderUpdate(self, bstrLogInID, bstrData):
                    """委託更新事件"""
                    logger.debug(f"OnOrderUpdate: {bstrLogInID} - {bstrData}")

                def OnFillUpdate(self, bstrLogInID, bstrData):
                    """成交更新事件"""
                    logger.debug(f"OnFillUpdate: {bstrLogInID} - {bstrData}")

            # 註冊事件處理器
            self.SKOrderEvent = SKOrderLibEvent(self)
            self.SKOrderLibEventHandler = comtypes.client.GetEvents(
                self.m_pSKOrder,
                self.SKOrderEvent
            )
            logger.info("成功註冊 OrderLib 事件處理器")

        except Exception as e:
            logger.error(f"註冊 OrderLib 事件處理器失敗: {e}")
            raise

    def set_authority(self, authority_flag: int = 0) -> Tuple[int, str]:
        """
        設定連線環境

        Args:
            authority_flag: 0=正式環境, 1=正式環境SGX, 2=測試環境, 3=測試環境SGX

        Returns:
            (錯誤代碼, 訊息)
        """
        if self.m_pSKCenter is None:
            self._create_objects()

        nCode = self.m_pSKCenter.SKCenterLib_SetAuthority(authority_flag)
        msg = self.m_pSKCenter.SKCenterLib_GetReturnCodeMessage(nCode)

        env_name = {
            0: "正式環境",
            1: "正式環境SGX",
            2: "測試環境",
            3: "測試環境SGX"
        }.get(authority_flag, "未知環境")

        logger.info(f"設定連線環境: {env_name}, 回傳: {msg}")
        return nCode, msg

    def login(self, user_id: str, password: str) -> Tuple[int, str]:
        """
        登入群益 API

        Args:
            user_id: 使用者帳號
            password: 使用者密碼

        Returns:
            (錯誤代碼, 訊息)
        """
        if self.m_pSKCenter is None:
            self._create_objects()

        try:
            nCode = self.m_pSKCenter.SKCenterLib_Login(user_id, password)
            msg = self.m_pSKCenter.SKCenterLib_GetReturnCodeMessage(nCode)

            if nCode == 0:  # 登入成功
                self.user_id = user_id
                self.is_logged_in = True
                logger.info(f"登入成功: {user_id}")
            else:
                logger.error(f"登入失敗: {msg}")

            return nCode, msg
        except Exception as e:
            logger.error(f"登入過程發生錯誤: {e}")
            raise

    def initialize_order(self) -> Tuple[int, str]:
        """
        初始化下單元件

        Returns:
            (錯誤代碼, 訊息)
        """
        if not self.is_logged_in:
            return -1, "尚未登入"

        try:
            nCode = self.m_pSKOrder.SKOrderLib_Initialize()
            msg = self.m_pSKCenter.SKCenterLib_GetReturnCodeMessage(nCode)
            logger.info(f"初始化下單元件: {msg}")
            return nCode, msg
        except Exception as e:
            logger.error(f"初始化下單元件失敗: {e}")
            raise

    def get_user_account(self) -> Tuple[int, str]:
        """
        取得使用者帳戶資料

        Returns:
            (錯誤代碼, 訊息)
        """
        if not self.is_logged_in:
            return -1, "尚未登入"

        try:
            nCode = self.m_pSKOrder.GetUserAccount()
            msg = self.m_pSKCenter.SKCenterLib_GetReturnCodeMessage(nCode)
            logger.info(f"取得帳戶資料: {msg}")
            return nCode, msg
        except Exception as e:
            logger.error(f"取得帳戶資料失敗: {e}")
            raise

    def read_cert(self) -> Tuple[int, str]:
        """
        讀取憑證

        Returns:
            (錯誤代碼, 訊息)
        """
        if not self.is_logged_in:
            return -1, "尚未登入"

        try:
            nCode = self.m_pSKOrder.ReadCertByID(self.user_id)
            msg = self.m_pSKCenter.SKCenterLib_GetReturnCodeMessage(nCode)
            logger.info(f"讀取憑證: {msg}")
            return nCode, msg
        except Exception as e:
            logger.error(f"讀取憑證失敗: {e}")
            raise

    def connect_reply(self) -> Tuple[int, str]:
        """
        連接回報主機

        Returns:
            (錯誤代碼, 訊息)
        """
        if not self.is_logged_in:
            return -1, "尚未登入"

        try:
            nCode = self.m_pSKReply.SKReplyLib_ConnectByID(self.user_id)
            msg = self.m_pSKCenter.SKCenterLib_GetReturnCodeMessage(nCode)
            logger.info(f"連接回報主機: {msg}")
            return nCode, msg
        except Exception as e:
            logger.error(f"連接回報主機失敗: {e}")
            raise

    def get_api_version(self) -> str:
        """
        取得 API 版本

        Returns:
            版本資訊字串
        """
        if self.m_pSKCenter is None:
            self._create_objects()

        version = self.m_pSKCenter.SKCenterLib_GetSKAPIVersionAndBit("xxxxxxxxxx")
        logger.info(f"API 版本: {version}")
        return version

    def logout(self):
        """登出並釋放資源"""
        self.is_logged_in = False
        self.user_id = None
        logger.info("已登出")


if __name__ == "__main__":
    """
    此模組不應直接執行
    請使用 examples/main.py 作為程式進入點
    """
    print("=" * 60)
    print("⚠️  警告：請勿直接執行此模組")
    print("=" * 60)
    print("\n此檔案是登入模組，不應直接執行。")
    print("\n正確使用方式：")
    print("  1. 設定環境變數（.env 檔案）")
    print("  2. 執行：python examples\\main.py")
    print("\n詳細說明請參考：")
    print("  - docs/QUICKSTART.md")
    print("  - docs/README.md")
    print("=" * 60)
