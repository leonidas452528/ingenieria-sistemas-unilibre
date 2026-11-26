@echo off
REM ===== Examen G4: quita del firewall las reglas que agrego FIREWALL_ABRIR.bat =====
net session >nul 2>&1
if errorlevel 1 (
  echo Pidiendo permisos de administrador...
  powershell -NoProfile -Command "Start-Process -FilePath '%~f0' -Verb RunAs"
  exit /b
)
for %%r in ("G4 ping" "G4 DNS UDP" "G4 DNS TCP" "G4 DNS" "G4 HTTP") do netsh advfirewall firewall delete rule name=%%r >nul 2>&1
echo Reglas del examen eliminadas. El firewall quedo como estaba.
netsh advfirewall firewall show rule name=all | findstr /c:"G4 "
pause
