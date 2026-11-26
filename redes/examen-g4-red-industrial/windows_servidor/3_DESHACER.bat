@echo off
net session >nul 2>&1
if errorlevel 1 (
  powershell -NoProfile -Command "Start-Process -FilePath '%~f0' -Verb RunAs"
  exit /b
)
REM Devuelve el adaptador cableado a DHCP. Las reglas del firewall se quitan con FIREWALL_CERRAR.bat
set "NIC="
for /f "usebackq delims=" %%a in (`powershell -NoProfile -Command "(Get-NetAdapter -Physical | Where-Object { $_.MediaType -eq '802.3' } | Sort-Object { $_.Status -ne 'Up' } | Select-Object -First 1).Name"`) do set "NIC=%%a"
if "%NIC%"=="" set "NIC=Ethernet"
netsh interface ip set address "%NIC%" dhcp
netsh interface ip set dns "%NIC%" dhcp
net start SharedAccess >nul 2>&1
echo Listo.
pause
