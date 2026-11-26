@echo off
REM ===== Examen G4: PC Windows como servidor DNS (R6, VLAN 350) =====
REM Antes: ejecutar FIREWALL_ABRIR.bat una vez.  Cable en: SW2-3 puerto Fa0/1
net session >nul 2>&1
if errorlevel 1 (
  echo Pidiendo permisos de administrador...
  powershell -NoProfile -Command "Start-Process -FilePath '%~f0' -Verb RunAs"
  exit /b
)
set "NIC="
for /f "usebackq delims=" %%a in (`powershell -NoProfile -Command "(Get-NetAdapter -Physical | Where-Object { $_.MediaType -eq '802.3' } | Sort-Object { $_.Status -ne 'Up' } | Select-Object -First 1).Name"`) do set "NIC=%%a"
if "%NIC%"=="" set "NIC=Ethernet"
echo Adaptador cableado: "%NIC%"   (si no es el correcto: edita este .bat, quita el REM de la linea  REM set "NIC=Ethernet"  y pon el nombre real)
REM set "NIC=Ethernet"
netsh interface ip set address "%NIC%" static 172.16.4.2 255.255.255.128 172.16.4.1
netsh interface ip set dns "%NIC%" static 172.16.4.2
timeout /t 3 >nul
ipconfig | findstr /i "IPv4 Mascara Subnet Puerta Gateway"
echo.
echo Probando el gateway 172.16.4.1 ...
ping -n 2 172.16.4.1
echo.
echo Iniciando el servidor DNS (deja esta ventana abierta; Ctrl+C para detener)
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0servidor_g4.ps1" -Rol DNS
pause
