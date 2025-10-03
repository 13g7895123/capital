@echo off
REM 群益 API 專案安裝腳本

echo ========================================
echo 群益 API Python 專案安裝
echo ========================================

REM 檢查 Python 是否已安裝
python --version >nul 2>&1
if errorlevel 1 (
    echo 錯誤: 未找到 Python，請先安裝 Python
    pause
    exit /b 1
)

echo.
echo [1/4] 建立虛擬環境...
if not exist venv (
    python -m venv venv
    echo ✓ 虛擬環境建立完成
) else (
    echo ✓ 虛擬環境已存在
)

echo.
echo [2/4] 啟動虛擬環境...
call venv\Scripts\activate.bat

echo.
echo [3/4] 安裝相依套件...
pip install -r requirements.txt

echo.
echo [4/4] 設定環境變數...
if not exist .env (
    copy .env.example .env
    echo ✓ 已建立 .env 檔案，請編輯並填入實際的帳號密碼
    notepad .env
) else (
    echo ✓ .env 檔案已存在
)

echo.
echo ========================================
echo 安裝完成！
echo ========================================
echo.
echo 使用方法:
echo 1. 編輯 .env 檔案，填入帳號密碼
echo 2. 執行: python main.py
echo.
pause
