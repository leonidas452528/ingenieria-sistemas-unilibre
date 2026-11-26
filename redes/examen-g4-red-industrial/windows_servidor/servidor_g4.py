#!/usr/bin/env python3
"""Servidor DNS + HTTP del examen G4 (respaldo en Python; la versión principal es servidor_g4.ps1).
   python servidor_g4.py dns|http|ambos [puerto_dns] [puerto_http] [ip]   (ip: escuchar solo en esa IP, ej. 172.16.4.2)
   DNS: www.industria.local -> 172.16.4.130 (registro A). HTTP: página que identifica al grupo y la red."""
import http.server, socket, struct, sys, threading

ZONE = {"www.industria.local": "172.16.4.130"}
PTR = {"2.4.16.172.in-addr.arpa": "dns.industria.local", "130.4.16.172.in-addr.arpa": "www.industria.local"}
PAGE = ("<!doctype html><meta charset='utf-8'><title>G4 · industria.local</title>"
        "<body style='font-family:sans-serif;background:#0f172a;color:#e2e8f0;padding:40px'>"
        "<h1>Grupo G4 · Red industrial e IoT</h1>"
        "<p>Servidor HTTP · Red R1 Supervisión · VLAN 310 · 172.16.4.130/26</p>"
        "<p>Universidad Libre · Redes de Computadores · www.industria.local</p></body>").encode()


def qname(data, i=12):
    labels = []
    while data[i]:
        labels.append(data[i + 1:i + 1 + data[i]].decode(errors="ignore"))
        i += data[i] + 1
    return ".".join(labels).lower(), i + 1


def encode_name(name):
    return b"".join(bytes([len(p)]) + p.encode() for p in name.split(".")) + b"\0"


def answer(data):
    """Respuesta DNS para una consulta (solo la primera pregunta)."""
    name, i = qname(data)
    qtype = struct.unpack("!H", data[i:i + 2])[0]
    question = data[12:i + 4]
    rr = b""
    if qtype == 1 and name in ZONE:
        rr = b"\xc0\x0c" + struct.pack("!HHIH", 1, 1, 60, 4) + socket.inet_aton(ZONE[name])
    elif qtype == 12 and name in PTR:
        rd = encode_name(PTR[name])
        rr = b"\xc0\x0c" + struct.pack("!HHIH", 12, 1, 60, len(rd)) + rd
    known = name in ZONE or name in PTR
    flags = 0x8580 if known else 0x8583          # respuesta autoritativa; NXDOMAIN si el nombre no existe
    return data[:2] + struct.pack("!HHHHH", flags, 1, 1 if rr else 0, 0, 0) + question + rr


def dns(port=53, host="0.0.0.0"):
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.bind((host, port))   # en Windows con Hyper-V/WSL usar la IP del examen: el 53 de 0.0.0.0 puede estar ocupado
    print(f"DNS escuchando en UDP {port}: {ZONE}")
    while True:
        data, peer = s.recvfrom(512)
        try:
            s.sendto(answer(data), peer)
            print(f"  consulta de {peer[0]}: {qname(data)[0]}")
        except Exception as e:
            print("  consulta inválida:", e)


class Page(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(PAGE)


if __name__ == "__main__":
    role = sys.argv[1] if len(sys.argv) > 1 else "ambos"
    dport = int(sys.argv[2]) if len(sys.argv) > 2 else 53
    hport = int(sys.argv[3]) if len(sys.argv) > 3 else 80
    host = sys.argv[4] if len(sys.argv) > 4 else "0.0.0.0"
    if role in ("dns", "ambos"):
        threading.Thread(target=dns, args=(dport, host), daemon=role == "ambos").start()
    if role in ("http", "ambos"):
        print(f"HTTP escuchando en TCP {hport}")
        http.server.ThreadingHTTPServer(("0.0.0.0", hport), Page).serve_forever()
