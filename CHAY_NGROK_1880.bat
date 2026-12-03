@echo off
chcp 65001 >nul
title [NGROK] - Public Port 1880 (Node-RED) ra Internet
cls
echo ==============================================================================
echo             DANG MO CONG 1880 (NODE-RED DASHBOARD) RA INTERNET
echo ==============================================================================
echo.
echo [*] Link Forwarding (https://...ngrok-free.app/ui) se hien thi ben duoi.
echo [*] Ban co the dung link do tren dien thoai de xem Dashboard tu xa.
echo.
"%~dp0ngrok.exe" http 1880
pause
