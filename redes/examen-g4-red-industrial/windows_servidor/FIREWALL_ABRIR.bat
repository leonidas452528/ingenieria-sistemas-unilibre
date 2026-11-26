@echo off
REM ===== Examen G4: abre en el firewall de Windows lo necesario =====
REM Permite: ping (ICMP eco), DNS (UDP y TCP 53) y HTTP (TCP 80). Para quitarlo: FIREWALL_CERRAR.bat
net session >nul 2>&1
if errorlevel 1 (
  echo Pidiendo permisos de administrador...
  powershell -NoProfile -Command "Start-Process -FilePath '%~f0' -Verb RunAs"
  exit /b
)
call :borrar >nul 2>&1
netsh advfirewall firewall add rule name="G4 ping" dir=in action=allow protocol=icmpv4:8,any
netsh advfirewall firewall add rule name="G4 DNS UDP" dir=in action=allow protocol=UDP localport=53
netsh advfirewall firewall add rule name="G4 DNS TCP" dir=in action=allow protocol=TCP localport=53
netsh advfirewall firewall add rule name="G4 HTTP" dir=in action=allow protocol=TCP localport=80
echo.
echo Reglas del examen activas:
netsh advfirewall firewall show rule name=all | findstr /c:"G4 "
echo.
echo Listo. Ahora ejecuta 1_SERVIDOR_DNS.bat (o 2_SERVIDOR_HTTP.bat).
pause
exit /b

:borrar
netsh advfirewall firewall delete rule name="G4 ping"
netsh advfirewall firewall delete rule name="G4 DNS UDP"
netsh advfirewall firewall delete rule name="G4 DNS TCP"
netsh advfirewall firewall delete rule name="G4 DNS"
netsh advfirewall firewall delete rule name="G4 HTTP"
exit /b
