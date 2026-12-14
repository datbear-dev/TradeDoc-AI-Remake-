@echo off
title TradeDoc-AI Server
cd /d "%~dp0"
echo ===================================================
echo     DANG KHOI CHAY TRADEDOC-AI WEB APPLICATION
echo ===================================================
echo Dang mo trinh duyet tai: http://localhost:8501
timeout /t 2 >nul
start "" "http://localhost:8501"
python app.py
pause
