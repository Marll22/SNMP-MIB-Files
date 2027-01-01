# Crestron UDP Discovery

A lightweight, dependency-free Python tool that replicates Crestron Toolbox's
UDP device discovery. It broadcasts a discovery request on UDP port 41794 and
parses the replies, reporting each Crestron device's IP, hostname, model,
firmware version, build date, serial and MAC address.

```
IP_ADDRESS       MODEL            FW_VERSION       MAC                SERIAL        HOSTNAME
-------------------------------------------------------------------------------------------
192.168.1.54     CP4              2.8006.00284     00:10:7f:xx:xx:xx  XXXXXXXXXXXX  CP4-LIVINGROOM
                 built Mar  2 2026
192.168.1.93     TS-1070          2.004.1033       00:10:7f:xx:xx:xx  XXXXXXXX      TS-1070-XXXXXXXXXXXX
                 built Thu Jul 27 16:53:57 MDT 2023
192.168.1.96     XIO-CLOUD-GATEWAY 4.0002.00051    00:10:7f:xx:xx:xx  XXXXXXXX      xio-cloud-gateway-01
```

## Usage

```bash
python crestron_discovery.py                 # scan all local subnets, 6s window
python crestron_discovery.py -t 10           # longer listen window
python crestron_discovery.py -b 10.0.5.255   # add a directed broadcast (other VLAN)
python crestron_discovery.py --no-web        # skip the TCP 443 web-UI check
python crestron_discovery.py --json          # machine-readable output
python crestron_discovery.py --csv           # CSV for inventory
python crestron_discovery.py --raw           # include raw reply hex (table mode)
```

After discovery, each device is probed with a quick parallel **TCP connect to
port 443** to flag whether it exposes a web UI (`WEB` column; `web: true/false`
in JSON/CSV). It's a bare connect, no HTTP request is sent. Disable with
`--no-web`.

- **Python 3.7+**, standard library only. Runs on Windows, Linux and macOS.
- No elevated privileges needed on Windows; on Linux/macOS, binding UDP 41794
  works as a normal user, but a restrictive firewall may require adjustment.

## How it works

Every Crestron device runs an unauthenticated auto-discovery responder on
**UDP port 41794** — the same service Crestron Toolbox uses to build its device
list. (It can be disabled per device with `autodiscovery off` on the console.)

- **Request** — a 266-byte packet broadcast to port 41794:
  a fixed 10-byte header `14 00 00 00 01 04 00 03 00 00`, then the sender's
  hostname in ASCII at offset 10, zero-padded to 266 bytes. The name is
  cosmetic.
- **Response** — a 394-byte packet whose first byte is `0x15`. The device
  **hostname** is at offset 10 (null-padded); an **info block** at offset 266
  carries `MODEL [vVERSION (BUILD DATE), #SERIAL] @E-MACADDR`. The serial is
  prefixed `#` or `%`, and the MAC is 12 hex digits after `@E-`.

This is passive device identification only — it talks to the device's own
advertised discovery service and does not log in or change any configuration.

### Scope and caveats

- **LAN/VLAN only.** The broadcast does not cross routers. To reach another
  subnet, run the tool from a host on that subnet, or pass that subnet's
  directed broadcast with `-b` *and* have the router configured to forward
  directed broadcasts (most won't by default).
- **Close Crestron Toolbox first.** Toolbox holds UDP 41794; while it's open
  the tool can't bind the port and will say so.

## What changed from the first version

The original script failed to find devices in common setups. The fixes:

1. **Multi-homed broadcast (the big one).** The old script sent only to
   `255.255.255.255`. On a host with more than one NIC, the OS routes the
   limited broadcast out a *single* interface (the default route), so devices
   on any other subnet were never queried — the script would find nothing.
   It now sends a **directed broadcast per local interface** (plus the limited
   broadcast), and accepts extra targets via `-b`.
2. **Robust hostname parsing.** The old parser required an uppercase
   `[A-Z0-9_-]{4,}` hostname, which silently dropped real devices with
   lowercase or dotted hostnames (e.g. `xio-cloud-gateway-01`,
   `localhost.localdomain`). Hostname is now read from its fixed offset, with a
   null-delimited fallback.
3. **Don't drop devices for missing fields.** MAC, serial and version are
   extracted when present but are no longer mandatory, so unusual devices still
   show up. Serial recognises both the `#` and `%` prefixes.
4. **Added:** JSON/CSV output, serial-number extraction, a follow-up TCP 443
   web-UI check (`--no-web` to skip), repeated sends across the listen window,
   and self-reply filtering.

## License

See [LICENSE](LICENSE).
