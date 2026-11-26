#!/usr/bin/env python3
"""Carga un IOS por Xmodem a un Catalyst que está en el boot loader (switch:), sin minicom.
   python3 revivir_3560.py [ios/c3560.bin] [/dev/ttyUSB0] [128|1k|sx] [57600]
   Deja el switch a 9600 y arrancando el IOS nuevo."""
import binascii, os, re, select, subprocess, sys, time
import g4

SOH, STX, EOT, ACK, NAK, CAN = 1, 2, 4, 6, 0x15, 0x18


def xmodem_send(fd, data, bs=128, log=print):
    """Xmodem-CRC sin control de flujo. Reintenta a los 3 s y registra lo que responde el receptor."""
    def get(t):
        if select.select([fd], [], [], t)[0]:
            return os.read(fd, 1)[0]
    while get(0.2) is not None:   # descartar lo pendiente y esperar una 'C' fresca del receptor
        pass
    t = time.time()
    while get(1) != ord("C"):
        if time.time() - t > 15:
            log("  !! el switch no pidió datos ('C') en 15 s")
            return False
    blocks = (len(data) + bs - 1) // bs
    for n in range(1, blocks + 1):
        chunk = data[(n - 1) * bs: n * bs].ljust(bs, b"\x1a")
        pkt = bytes([SOH if bs == 128 else STX, n % 256, 255 - n % 256]) + chunk + \
            binascii.crc_hqx(chunk, 0).to_bytes(2, "big")
        for attempt in range(10):
            os.write(fd, pkt)
            c = get(3)
            while c is not None and c not in (ACK, NAK, CAN):   # 'C' sobrante del inicio u otros bytes
                if n > 1:
                    log(f"  byte inesperado 0x{c:02x} en el bloque {n}")
                c = get(0.5) if c == ord("C") else get(3)
            if c == ACK:
                break
            if c == CAN:
                log(f"  !! el switch canceló (CAN) en el bloque {n}")
                return False
            log(f"  bloque {n}: {'NAK' if c == NAK else 'sin respuesta'}, reintento {attempt + 1}")
        else:
            return False
        if n % 2048 == 0:
            log(f"  {n * bs / 1e6:.1f} MB de {len(data) / 1e6:.1f}")
    for _ in range(10):
        os.write(fd, bytes([EOT]))
        if get(3) == ACK:
            return True
    return False


img = sys.argv[1] if len(sys.argv) > 1 else "ios/c3560.bin"
dev = sys.argv[2] if len(sys.argv) > 2 else "/dev/ttyUSB0"
mode = sys.argv[3] if len(sys.argv) > 3 else "128"   # "1k" es más rápido pero algunos boot loader lo cancelan
rate = int(sys.argv[4]) if len(sys.argv) > 4 else 57600   # 115200 da errores de CRC en algunos boot loader
name = os.path.basename(img)
size = os.path.getsize(img)

link = None
for baud in (115200, 57600, 9600):
    s = g4.Serial(dev, baud)
    s.send(b"\r")
    if re.search(r"switch:\s*$", s.expect(r"switch:\s*$", 3)):
        link = s
        break
    os.close(s.fd)
if not link:
    raise SystemExit("no veo el prompt 'switch:' a 115200, 57600 ni 9600")
print(f"boot loader a {baud} baudios")
if baud != rate:   # a 9600 serían ~5 h
    link.send(f"set BAUD {rate}\r".encode())
    time.sleep(1)
    os.close(link.fd)
    link = g4.Serial(dev, rate)
    link.send(b"\r")
    link.expect(r"switch:\s*$", 3)

SW = r"switch:\s*$"
link.send(b"flash_init\r"); print(link.expect(SW, 60).strip()[-200:])
link.send(f"copy xmodem: flash:{name}\r".encode())
out = link.expect(r"(?i)begin|xmodem|C{2,}", 15)
print(out.strip())
if not re.search(r"(?i)begin|xmodem|C{2,}", out):
    raise SystemExit("el boot loader no aceptó 'copy xmodem:'; revisar la salida de arriba")
one_k = mode == "1k" and "1K" in out.upper()
print(f"enviando {size} bytes con {'Xmodem-1K' if one_k else 'Xmodem'}… (no tocar el cable)", flush=True)
t0 = time.time()
if mode == "sx":   # lrzsz estándar
    ok = subprocess.run(["sx", "-X", img], stdin=link.fd, stdout=link.fd).returncode == 0
else:
    ok = xmodem_send(link.fd, open(img, "rb").read(), 1024 if one_k else 128, lambda m: print(m, flush=True))
print(f"\nenvío {'completo' if ok else 'INCOMPLETO'} en {(time.time() - t0) / 60:.1f} min", flush=True)
print(link.expect(SW, 120).strip()[-300:])

link.send(b"dir flash:\r")
d = link.expect(SW, 30)
print(d)
m = re.search(rf"(\d+)\s+<date>\s+{re.escape(name)}", d)
if not m or int(m.group(1)) != size:
    raise SystemExit(f"!! tamaño en flash {m and m.group(1)} ≠ {size}: NO arrancar, repetir la transferencia")
print("tamaño correcto ✔ — vuelvo a 9600 y arranco el IOS")
link.send(b"set BAUD 9600\r")
time.sleep(1)
os.close(link.fd)
link = g4.Serial(dev, 9600)
link.send(b"\r"); link.expect(SW, 3)
link.send(f"boot flash:{name}\r".encode())
print(link.expect(r"(?i)press return|yes/no\]|autoinstall", 600)[-1500:])
os.close(link.fd)
print("\nListo: abre minicom a 9600 (minicom -D /dev/ttyUSB0 -b 9600) para seguir.")
