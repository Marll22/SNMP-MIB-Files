# IoT and smart home discovery

Local identifiers for smart-home devices, plus Ring and Amazon devices. Service types already in the December 31 CSV, such as `_matter._tcp`, `_hap._tcp`, `_hue._tcp`, `_shelly._tcp`, `_esphomelib._tcp` and `_ipp._tcp`, are not repeated. This pass adds TXT keys, query endpoints, DHCP fingerprints and OUIs.

## Matter and Thread

- IANA `matter` is TCP/UDP 5540. Commissionable nodes advertise `_matterc._udp`.
- Commissionable TXT keys: `D` discriminator (mandatory), `VP` vendor ID optionally plus product ID, `CM` commissioning mode, `DT` primary device type, `DN` device name, `RI` rotating device ID, `PH` pairing hint, `PI` pairing instruction.
- Operational instance names have the form `<CompressedFabricID>-<NodeID>._matter._tcp`.
- Thread border routers advertise `_meshcop._udp`. TXT keys include `rv`, `tv`, `sb`, `nn`, `xp`, `xa`, `vn` (vendor name) and `mn` (model name).

## HomeKit

`_hap._tcp` TXT keys: `c#`, `ff`, `id`, `md`, `pv`, `s#`, `sf`, `ci`, `sh`. `ci` is the accessory category: 2 bridges, 5 lighting, 6 locks, 7 outlets, 8 switches, 9 thermostats, 10 sensors, 11 security systems, 17 IP cameras, and others listed in the CSV.

## Vendor protocols

| Vendor | Discovery | Identity query | Platform page |
| --- | --- | --- | --- |
| Philips Hue | `_hue._tcp`, instance `Philips Hue - <last 6 of bridge ID>`, TXT `bridgeid` and `modelid` | `https://discovery.meethue.com` (cloud). SSDP was disabled in Q2 2022. | [Philips Hue](<PLATFORMS/Philips Hue.md>) |
| Shelly | `_shelly._tcp` and `_http._tcp`, TXT `gen=2` or `gen=3` | `GET /shelly` returns mac, model, gen, fw_id, ver, app | [Shelly](PLATFORMS/Shelly.md) |
| TP-Link Kasa/Tapo | UDP 9999 legacy; UDP 20002 and 20004 newer | `{"system":{"get_sysinfo":{}}}` on 9999 | [TP-Link](PLATFORMS/TP-Link.md) |
| Tuya | UDP 6666 plaintext, UDP 6667 encrypted, UDP 7000 for v3.5 | Broadcast JSON includes ip, gwId, productKey, version, mac | [Tuya](PLATFORMS/Tuya.md) |
| Belkin WeMo | SSDP ST `urn:Belkin:service:basicevent:1` | `setup.xml` on ports 49151–49159, commonly 49153 | [Belkin WeMo](<PLATFORMS/Belkin WeMo.md>) |
| LIFX | UDP 56700 | `GetVersion` / `StateVersion` product ID | CSV |
| Yeelight | UDP 1982, multicast 239.255.255.250 | Response `Location: yeelight://<ip>:55443`, `model`, `fw_ver` | CSV |
| ESPHome | `_esphomelib._tcp` | TXT version, mac, friendly_name, platform, board, network | CSV |
| Ring and Blink | DHCP hostname and MAC | No local inventory query collected | [Ring](PLATFORMS/Ring.md), [Amazon](PLATFORMS/Amazon.md) |
| Amazon Fire TV | DIAL through Whisperplay | ADB TCP 5555–5585 when debugging is enabled | [Amazon](PLATFORMS/Amazon.md) |

## Hubs, printers and other services

- SmartThings hubs: DHCP hostnames `st*`, `smartthings*`, `hub*`, `smarthub`, `samsung-*`, often with SmartThings or Samsung MAC prefixes.
- Hubitat C-8 Pro: DHCP option 55 `1,3,6,12,15,28,42`.
- Google Nest: DHCP MAC prefixes 18:B4:30, 64:16:66 and D8:EB:46. Nest Hub Gen 2 option 55 `1,3,6`.
- ecobee: `_ecobee._tcp` was already recorded. OUI 44:61:32.
- myQ / Chamberlain: LiftMaster option 55 `1,3,28,6`. OUI 00:15:25 is registered to Chamberlain Access Solutions.
- Printers: `_ipp._tcp` on TCP 631. TXT `ty` is make and model, `usb_MFG` and `usb_MDL` are IEEE-1284 strings, `product` is the PostScript product string. Raw printing uses `_pdl-datastream._tcp` on TCP 9100.
- MQTT brokers: TCP 1883. CoAP: UDP 5683, resource list at `/.well-known/core`.
- Broadlink: Home Assistant matches several Broadlink MAC prefixes. The python-broadlink discovery broadcast uses UDP port 80.

## Ring

Ring devices are mostly cloud-managed. Local identifiers collected:

- DHCP hostname `ring*` together with MAC prefixes 0C:AE:7D, 2C:AB:33, 94:E3:6D, 9C:76:13 and 34:15:13, from Home Assistant.
- A community post reports a doorbell hostname `RingPro-` followed by the last two MAC digits.
- Ring Video Doorbell DHCP option 55 `1,3,28,6`, with OUI 5C:47:5E.
- Ring OUIs from the nmap prefix list are listed in the CSV. Some prefixes that start with "Ring" belong to unrelated companies (RingCube, RingBell) and were excluded.
