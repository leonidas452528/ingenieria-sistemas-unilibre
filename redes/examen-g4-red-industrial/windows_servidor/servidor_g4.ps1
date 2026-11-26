# Servidor DNS + HTTP del examen G4 para Windows (sin instalar nada: solo PowerShell y .NET).
#   powershell -ExecutionPolicy Bypass -File servidor_g4.ps1 -Rol DNS|HTTP|Ambos
# DNS: www.industria.local -> 172.16.4.130 (registro A).  HTTP: página que identifica al grupo y la red.
param([ValidateSet('DNS', 'HTTP', 'Ambos')][string]$Rol = 'DNS', [int]$PuertoDns = 53, [int]$PuertoHttp = 80,
      [string]$IpDns = '172.16.4.2')

$Zona = @{ 'www.industria.local' = '172.16.4.130' }
$Ptr = @{ '2.4.16.172.in-addr.arpa' = 'dns.industria.local'; '130.4.16.172.in-addr.arpa' = 'www.industria.local' }
$Pagina = "<!doctype html><meta charset='utf-8'><title>G4 · industria.local</title>" +
          "<body style='font-family:sans-serif;background:#0f172a;color:#e2e8f0;padding:40px'>" +
          "<h1>Grupo G4 · Red industrial e IoT</h1>" +
          "<p>Servidor HTTP · Red R1 Supervisión · VLAN 310 · 172.16.4.130/26</p>" +
          "<p>Universidad Libre · Redes de Computadores · www.industria.local</p></body>"

function Get-NombreBytes([string]$n) {
    $b = New-Object System.Collections.Generic.List[byte]
    foreach ($p in $n.Split('.')) { $b.Add([byte]$p.Length); $b.AddRange([Text.Encoding]::ASCII.GetBytes($p)) }
    $b.Add(0)
    return , $b.ToArray()
}

function Get-Respuesta([byte[]]$d) {
    # nombre consultado (etiquetas a partir del byte 12)
    $i = 12; $partes = @()
    while ($d[$i] -ne 0) { $len = $d[$i]; $partes += [Text.Encoding]::ASCII.GetString($d, $i + 1, $len); $i += $len + 1 }
    $nombre = ($partes -join '.').ToLower()
    $i++
    $qtype = ($d[$i] -shl 8) -bor $d[$i + 1]
    $pregunta = [byte[]]$d[12..($i + 3)]
    $rr = New-Object System.Collections.Generic.List[byte]
    if ($qtype -eq 1 -and $Zona.ContainsKey($nombre)) {
        $rr.AddRange([byte[]](0xC0, 0x0C, 0, 1, 0, 1, 0, 0, 0, 60, 0, 4))
        $rr.AddRange([byte[]]([System.Net.IPAddress]::Parse($Zona[$nombre]).GetAddressBytes()))
    } elseif ($qtype -eq 12 -and $Ptr.ContainsKey($nombre)) {
        [byte[]]$rd = Get-NombreBytes $Ptr[$nombre]
        $rr.AddRange([byte[]](0xC0, 0x0C, 0, 12, 0, 1, 0, 0, 0, 60, 0, $rd.Length))
        $rr.AddRange([byte[]]$rd)
    }
    $conocido = $Zona.ContainsKey($nombre) -or $Ptr.ContainsKey($nombre)
    # ojo: asignar desde un 'if' convierte byte[] en Object[]; por eso se fuerza [byte[]] al usarlo
    [byte[]]$flags = if ($conocido) { 0x85, 0x80 } else { 0x85, 0x83 }   # autoritativa / NXDOMAIN
    $an = if ($rr.Count -gt 0) { 1 } else { 0 }
    $out = New-Object System.Collections.Generic.List[byte]
    $out.AddRange([byte[]]($d[0], $d[1]))
    $out.AddRange([byte[]]$flags)
    $out.AddRange([byte[]](0, 1, 0, $an, 0, 0, 0, 0))
    $out.AddRange([byte[]]$pregunta)
    $out.AddRange([byte[]]$rr.ToArray())
    Write-Host ("  consulta: {0} (tipo {1}) -> {2}" -f $nombre, $qtype, $(if ($an) { 'respondida' } elseif ($conocido) { 'sin registro de ese tipo' } else { 'NXDOMAIN' }))
    return , $out.ToArray()
}

$ServidorHttp = {
    param($puerto, $pagina)
    $l = New-Object System.Net.HttpListener
    $l.Prefixes.Add("http://+:$puerto/")
    $l.Start()
    while ($l.IsListening) {
        $ctx = $l.GetContext()
        $buf = [Text.Encoding]::UTF8.GetBytes($pagina)
        $ctx.Response.ContentType = 'text/html; charset=utf-8'
        $ctx.Response.ContentLength64 = $buf.Length
        $ctx.Response.OutputStream.Write($buf, 0, $buf.Length)
        $ctx.Response.OutputStream.Close()
    }
}

if ($Rol -eq 'HTTP') {
    Write-Host "HTTP escuchando en el puerto $PuertoHttp (Ctrl+C para salir)"
    & $ServidorHttp $PuertoHttp $Pagina
    exit
}
if ($Rol -eq 'Ambos') {
    $job = Start-Job -ScriptBlock $ServidorHttp -ArgumentList $PuertoHttp, $Pagina
    Start-Sleep 2
    Receive-Job $job
    Write-Host "HTTP escuchando en el puerto $PuertoHttp (en segundo plano)"
}
function Open-Dns {
    # Solo en la IP del examen: así convive con el proxy DNS de Hyper-V/WSL (SharedAccess), que usa otra IP.
    $local = New-Object System.Net.IPEndPoint([System.Net.IPAddress]::Parse($IpDns), $PuertoDns)
    return New-Object System.Net.Sockets.UdpClient($local)
}
try {
    $udp = Open-Dns
} catch {
    Write-Host "El puerto UDP $PuertoDns ya está en uso. Programas que lo tienen:" -ForegroundColor Yellow
    Get-NetUDPEndpoint -LocalPort $PuertoDns -ErrorAction SilentlyContinue | ForEach-Object {
        $proc = Get-Process -Id $_.OwningProcess -ErrorAction SilentlyContinue
        Write-Host ("  {0}:{1}  proceso {2} ({3})" -f $_.LocalAddress, $_.LocalPort, $_.OwningProcess, $proc.ProcessName)
    }
    Write-Host "Deteniendo temporalmente 'Uso compartido de conexión a Internet' (SharedAccess)..." -ForegroundColor Yellow
    Stop-Service SharedAccess -Force -ErrorAction SilentlyContinue
    Start-Sleep 2
    try { $udp = Open-Dns } catch {
        Write-Host "Sigue ocupado. Cierra el programa de la lista de arriba (o desactiva Hyper-V/WSL) y vuelve a intentar." -ForegroundColor Red
        Write-Host "Detalle: $_"
        Read-Host "Enter para salir"
        exit 1
    }
    Write-Host "Listo. Al terminar, 3_DESHACER.bat vuelve a iniciar SharedAccess." -ForegroundColor Green
}
$ep = New-Object System.Net.IPEndPoint([System.Net.IPAddress]::Any, 0)
Write-Host "DNS escuchando en ${IpDns}:${PuertoDns} (UDP): www.industria.local -> 172.16.4.130 (Ctrl+C para salir)" -ForegroundColor Green
while ($true) {
    $q = $udp.Receive([ref]$ep)
    try {
        $r = Get-Respuesta $q
        [void]$udp.Send($r, $r.Length, $ep)
    } catch { Write-Host "  consulta inválida: $_" }
}
