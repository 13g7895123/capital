@echo off
REM 群益 API DLL 註冊腳本
REM 需要以系統管理員身分執行

echo ========================================
echo 群益 API DLL 註冊工具
echo ========================================
echo.

REM 檢查是否以系統管理員身分執行
net session >nul 2>&1
if %errorLevel% neq 0 (
    echo 錯誤: 需要系統管理員權限！
    echo.
    echo 請右鍵點擊此檔案，選擇「以系統管理員身分執行」
    echo.
    pause
    exit /b 1
)

echo 正在註冊 COM 元件...
echo.

REM 切換到 libs 目錄
cd /d "%~dp0libs"

REM 註冊 SKCOM.dll
echo [1/4] 註冊 SKCOM.dll...
regsvr32 /s SKCOM.dll
if %errorLevel% equ 0 (
    echo ✓ SKCOM.dll 註冊成功
) else (
    echo ✗ SKCOM.dll 註冊失敗
)

REM 註冊 SKOrderLib.dll (如果存在)
if exist SKOrderLib.dll (
    echo [2/4] 註冊 SKOrderLib.dll...
    regsvr32 /s SKOrderLib.dll
    if %errorLevel% equ 0 (
        echo ✓ SKOrderLib.dll 註冊成功
    ) else (
        echo ✗ SKOrderLib.dll 註冊失敗
    )
)

REM 註冊 SKProxyLIB.dll
echo [3/4] 註冊 SKProxyLIB.dll...
regsvr32 /s SKProxyLIB.dll
if %errorLevel% equ 0 (
    echo ✓ SKProxyLIB.dll 註冊成功
) else (
    echo ✗ SKProxyLIB.dll 註冊失敗
)

REM 註冊 SKWebCALib.dll
echo [4/4] 註冊 SKWebCALib.dll...
regsvr32 /s SKWebCALib.dll
if %errorLevel% equ 0 (
    echo ✓ SKWebCALib.dll 註冊成功
) else (
    echo ✗ SKWebCALib.dll 註冊失敗
)

echo.
echo ========================================
echo COM 元件註冊完成！
echo ========================================
echo.
echo 現在可以執行 python test_dll.py 進行測試
echo.
pause
