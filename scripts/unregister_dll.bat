@echo off
REM 群益 API DLL 反註冊腳本
REM 需要以系統管理員身分執行

echo ========================================
echo 群益 API DLL 反註冊工具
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

echo 正在反註冊 COM 元件...
echo.

REM 切換到 libs 目錄
cd /d "%~dp0libs"

REM 反註冊 SKCOM.dll
echo [1/4] 反註冊 SKCOM.dll...
regsvr32 /s /u SKCOM.dll
if %errorLevel% equ 0 (
    echo ✓ SKCOM.dll 反註冊成功
) else (
    echo ✗ SKCOM.dll 反註冊失敗
)

REM 反註冊 SKOrderLib.dll (如果存在)
if exist SKOrderLib.dll (
    echo [2/4] 反註冊 SKOrderLib.dll...
    regsvr32 /s /u SKOrderLib.dll
    if %errorLevel% equ 0 (
        echo ✓ SKOrderLib.dll 反註冊成功
    ) else (
        echo ✗ SKOrderLib.dll 反註冊失敗
    )
)

REM 反註冊 SKProxyLIB.dll
echo [3/4] 反註冊 SKProxyLIB.dll...
regsvr32 /s /u SKProxyLIB.dll
if %errorLevel% equ 0 (
    echo ✓ SKProxyLIB.dll 反註冊成功
) else (
    echo ✗ SKProxyLIB.dll 反註冊失敗
)

REM 反註冊 SKWebCALib.dll
echo [4/4] 反註冊 SKWebCALib.dll...
regsvr32 /s /u SKWebCALib.dll
if %errorLevel% equ 0 (
    echo ✓ SKWebCALib.dll 反註冊成功
) else (
    echo ✗ SKWebCALib.dll 反註冊失敗
)

echo.
echo ========================================
echo COM 元件反註冊完成！
echo ========================================
echo.
pause
