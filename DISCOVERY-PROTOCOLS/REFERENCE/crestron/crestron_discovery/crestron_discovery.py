#!/usr/bin/env python3
"""
Crestron UDP Discovery

Detects Crestron devices on the local network using their built-in
auto-discovery service (unauthenticated UDP, port 41794) -- the same
mechanism Crestron Toolbox uses to populate its device list.

Protocol (reverse-engineered, cross-checked against live hardware):
  Request  : 266 bytes = 10-byte header + ASCII sender name, zero-padded.
             header = 14 00 00 00 01 04 00 03 00 00
  Response : 394 bytes, first byte 0x15. Device hostname at offset 10
             (null-padded); an info block at offset 266 of the form
             "MODEL [vVERSION (BUILD DATE), #SERIAL] @E-MACADDR"
             (serial is prefixed '#' or '%'; MAC is 12 hex digits).

After discovery, each device is probed with a quick TCP connect to port 443
to flag whether it exposes a web UI (disable with --no-web).

Notes:
  * LAN/VLAN only -- the broadcast does not cross routers.
  * Close Crestron Toolbox first; it holds UDP 41794 and the bind fails.
  * Passive device identification only: it does not log in or change config.
    The 443 check is a bare TCP connect -- no request is sent.

Stdlib only; runs on Windows, Linux and macOS.

Usage:
    python crestron_discovery.py                  # scan all local subnets, 6s
    python crestron_discovery.py -t 10            # longer window
    python crestron_discovery.py -b 10.0.5.255    # add a directed broadcast
    python crestron_discovery.py --no-web         # skip the TCP 443 web check
    python crestron_discovery.py --json           # machine-readable output
    python crestron_discovery.py --csv            # CSV output
    python crestron_discovery.py --raw            # include raw reply hex
"""

import argparse
import csv
import io
import json
import re
import socket
import sys
import time
from concurrent.futures import ThreadPoolExecutor

PORT = 41794
HTTPS_PORT = 443
HEADER = bytes([0x14, 0x00, 0x00, 0x00, 0x01, 0x04, 0x00, 0x03, 0x00, 0x00])
REQUEST_LEN = 266
NAME_OFFSET = 10

RESP_MAGIC = 0x15
HOSTNAME_OFFSET = 10
HOSTNAME_LEN = 256
INFO_OFFSET = 266

# Info block: "MODEL [vVERSION (BUILD), #SERIAL] @E-MAC"
RE_MODEL = re.compile(r"^\s*(\S+)")
RE_FIRMWARE = re.compile(r"\[v((?:\d+\.)*\d+)")
RE_BUILD = re.compile(r"\(([^)]+)\)")
RE_SERIAL = re.compile(r"[#%]([^\]\s]+)")          # serial is prefixed # or %
RE_MAC = re.compile(r"@E-([0-9a-fA-F]{12})")


def build_request(sender_name):
    """266-byte discovery request: header + ASCII name, zero-padded."""
    pkt = bytearray(REQUEST_LEN)
    pkt[0:len(HEADER)] = HEADER
    name = sender_name.encode("ascii", "ignore")[: REQUEST_LEN - NAME_OFFSET - 1]
    pkt[NAME_OFFSET:NAME_OFFSET + len(name)] = name
    return bytes(pkt)


def local_ipv4s():
    """Best-effort list of this host's IPv4 addresses (stdlib only)."""
    addrs = set()
    try:
        for info in socket.getaddrinfo(socket.gethostname(), None, socket.AF_INET):
            addrs.add(info[4][0])
    except OSError:
        pass
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        addrs.add(s.getsockname()[0])
        s.close()
    except OSError:
        pass
    addrs.discard("127.0.0.1")
    return sorted(addrs)


def default_broadcasts(extra):
    """Limited broadcast + a /24 directed broadcast per local IPv4, + extras.

    The per-interface directed broadcast is the key fix over a single
    255.255.255.255 send: on a multi-homed host the limited broadcast only
    egresses one interface, so devices on other subnets are never queried.
    """
    targets = ["255.255.255.255"]
    for ip in local_ipv4s():
        parts = ip.split(".")
        if len(parts) == 4:
            targets.append(".".join(parts[:3] + ["255"]))
    targets.extend(extra or [])
    seen, out = set(), []
    for t in targets:
        if t not in seen:
            seen.add(t)
            out.append(t)
    return out


def tcp_open(ip, port=HTTPS_PORT, timeout=1.0):
    """True if a TCP connect to ip:port succeeds (a bare connect, no request)."""
    try:
        with socket.create_connection((ip, port), timeout=timeout):
            return True
    except OSError:
        return False


def add_web_status(devices, timeout=1.0):
    """Probe each device's TCP 443 in parallel; set d['web'] = True/False."""
    if not devices:
        return
    with ThreadPoolExecutor(max_workers=min(32, len(devices))) as ex:
        results = ex.map(lambda d: tcp_open(d["ip"], HTTPS_PORT, timeout), devices)
        for d, ok in zip(devices, results):
            d["web"] = ok


def parse_reply(data):
    """Return a dict of device fields, or None if it isn't a discovery reply."""
    if len(data) <= HOSTNAME_OFFSET or data[0] != RESP_MAGIC:
        return None

    hostname = data[HOSTNAME_OFFSET:HOSTNAME_OFFSET + HOSTNAME_LEN]
    hostname = hostname.split(b"\x00", 1)[0].decode("ascii", "replace").strip()

    info = ""
    if len(data) > INFO_OFFSET:
        info = data[INFO_OFFSET:].replace(b"\x00", b" ").decode("ascii", "replace").strip()

    # Fallback: null-split everything after the header, keep printable tokens.
    if not hostname or not info:
        fields = []
        for chunk in data[HOSTNAME_OFFSET:].split(b"\x00"):
            t = chunk.decode("ascii", "ignore").strip()
            if t and re.match(r"^[\x20-\x7e]+$", t) and re.search(r"[A-Za-z]", t):
                fields.append(t)
        if not hostname and fields:
            hostname = fields[0]
        if not info and fields:
            info = fields[-1]

    def grp(rx):
        m = rx.search(info)
        return m.group(1) if m else ""

    mac_raw = grp(RE_MAC).lower()
    mac = ":".join(mac_raw[i:i + 2] for i in range(0, 12, 2)) if mac_raw else ""

    return {
        "hostname": hostname,
        "model": grp(RE_MODEL),
        "firmware": grp(RE_FIRMWARE),
        "build": grp(RE_BUILD),
        "serial": grp(RE_SERIAL),
        "mac": mac,
        "info": info,
    }


def scan(sender_name, timeout, broadcasts):
    """Broadcast discovery and collect replies keyed by source IP."""
    request = build_request(sender_name)

    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
    try:
        sock.bind(("0.0.0.0", PORT))
    except OSError as e:
        raise SystemExit(
            f"ERROR: cannot bind UDP {PORT}: {e}\n"
            "Is Crestron Toolbox (or another scanner) running? Close it and retry."
        )
    sock.settimeout(0.3)

    mine = set(local_ipv4s())
    deadline = time.time() + timeout
    next_sends = [time.time(), time.time() + timeout / 3.0, time.time() + 2 * timeout / 3.0]
    found = {}

    while time.time() < deadline:
        if next_sends and time.time() >= next_sends[0]:
            next_sends.pop(0)
            for bcast in broadcasts:
                try:
                    sock.sendto(request, (bcast, PORT))
                except OSError:
                    pass
        try:
            data, addr = sock.recvfrom(2048)
        except socket.timeout:
            continue
        ip = addr[0]
        if ip in mine or data == request:
            continue
        parsed = parse_reply(data)
        if not parsed:
            continue
        parsed["ip"] = ip
        parsed["raw"] = data.hex()
        found.setdefault(ip, parsed)

    sock.close()
    return list(found.values())


def print_table(devices, show_raw, show_web):
    web_col = f"{'WEB':<5}" if show_web else ""
    hdr = (f"{'IP_ADDRESS':<16} {'MODEL':<16} {'FW_VERSION':<16} {'MAC':<18} "
           f"{'SERIAL':<16} {web_col}HOSTNAME")
    print(hdr)
    print("-" * len(hdr))
    for d in sorted(devices, key=lambda x: tuple(int(o) for o in x['ip'].split('.'))):
        web = f"{('yes' if d.get('web') else '-'):<5}" if show_web else ""
        print(f"{d['ip']:<16} {d['model'] or '?':<16} {d['firmware'] or '?':<16} "
              f"{d['mac'] or '?':<18} {d['serial'] or '?':<16} {web}{d['hostname'] or '?'}")
        if d["build"]:
            print(f"{'':<16} built {d['build']}")
        if show_raw:
            print(f"{'':<16} raw[{len(d['raw'])//2}]: {d['raw']}")


def main(argv=None):
    ap = argparse.ArgumentParser(
        description="Detect Crestron devices via UDP auto-discovery (port 41794).")
    ap.add_argument("-t", "--timeout", type=float, default=6.0,
                    help="listen window in seconds (default 6)")
    ap.add_argument("-n", "--name", default=socket.gethostname(),
                    help="sender name field (cosmetic)")
    ap.add_argument("-b", "--broadcast", action="append", metavar="ADDR",
                    help="additional broadcast target (repeatable), e.g. 10.0.5.255")
    ap.add_argument("--no-web", action="store_true",
                    help="skip the follow-up TCP 443 web-UI check")
    ap.add_argument("--json", action="store_true", help="output JSON")
    ap.add_argument("--csv", action="store_true", help="output CSV")
    ap.add_argument("--raw", action="store_true", help="include raw reply hex (table mode)")
    args = ap.parse_args(argv)

    targets = default_broadcasts(args.broadcast)
    quiet = args.json or args.csv
    if not quiet:
        print(f"Broadcasting discovery to {', '.join(targets)} on UDP {PORT} "
              f"(sender '{args.name}', {args.timeout:g}s window)...\n")

    devices = scan(args.name, args.timeout, targets)

    show_web = not args.no_web
    if show_web:
        add_web_status(devices)

    cols = ["ip", "hostname", "model", "firmware", "build", "serial", "mac"]
    if show_web:
        cols.append("web")
    if args.json:
        print(json.dumps([{k: d[k] for k in cols} for d in devices], indent=2))
    elif args.csv:
        buf = io.StringIO()
        w = csv.DictWriter(buf, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        for d in devices:
            w.writerow({k: d[k] for k in cols})
        sys.stdout.write(buf.getvalue())
    else:
        print_table(devices, args.raw, show_web)
        print(f"\nDone. {len(devices)} Crestron device(s) found.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
