@echo off
chcp 65001 >nul
title 動画→音声 変換ツール

echo ================================================
echo   動画^→音声 変換ツール を起動しています...
echo ================================================
echo.

:: Python3 を優先して起動
where python >nul 2>&1
if %errorlevel% == 0 (
    python server.py
    goto end
)

where python3 >nul 2>&1
if %errorlevel% == 0 (
    python3 server.py
    goto end
)

:: Python が見つからない場合
echo [エラー] Python が見つかりません。
echo Python をインストールしてください: https://www.python.org/downloads/
echo.
echo または Node.js がある場合は start_node.bat を使ってください。
pause
exit /b 1

:end
pause
