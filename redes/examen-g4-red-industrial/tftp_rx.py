#!/usr/bin/env python3
"""Servidor TFTP mínimo que solo recibe (WRQ): para sacar el IOS de un switch a la laptop.
   sudo python3 tftp_rx.py [carpeta] [puerto=69]
   En el switch:  copy flash:<imagen>.bin tftp://<IP laptop>/<imagen>.bin"""
import os, socket, struct, sys


def serve(folder, port=69, once=False):
    os.makedirs(folder, exist_ok=True)
    srv = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    srv.bind(("0.0.0.0", port))
    print(f"TFTP esperando en el puerto {port}; guarda en {os.path.abspath(folder)}")
    while True:
        pkt, peer = srv.recvfrom(1024)
        if struct.unpack("!H", pkt[:2])[0] != 2:           # solo WRQ
            srv.sendto(struct.pack("!HH", 5, 4) + b"solo escritura\0", peer)
            continue
        name = os.path.basename(pkt[2:].split(b"\0")[0].decode(errors="ignore")) or "imagen.bin"
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)   # TFTP: la transferencia va por otro puerto
        s.bind(("0.0.0.0", 0))
        s.settimeout(10)
        s.sendto(struct.pack("!HH", 4, 0), peer)            # ACK 0; sin opciones → bloques de 512
        expected, total = 1, 0
        with open(os.path.join(folder, name), "wb") as f:
            while True:
                try:
                    data, p = s.recvfrom(4 + 65536)
                except socket.timeout:
                    print("\n!! se cortó la transferencia"); break
                op, blk = struct.unpack("!HH", data[:4])
                if op != 3 or p != peer:
                    continue
                if blk == expected % 65536:
                    f.write(data[4:]); total += len(data) - 4; expected += 1
                    if blk % 2000 == 0:
                        print(f"\r  {name}: {total / 1e6:.1f} MB", end="", flush=True)
                s.sendto(struct.pack("!HH", 4, blk), peer)       # ACK (también re-ACK de duplicados)
                if blk == expected % 65536 - 1 and len(data) - 4 < 512:
                    print(f"\r  {name}: {total} bytes recibidos ✔"); break
        s.close()
        if once:
            return os.path.join(folder, name)


if __name__ == "__main__":
    serve(sys.argv[1] if len(sys.argv) > 1 else "ios", int(sys.argv[2]) if len(sys.argv) > 2 else 69)
