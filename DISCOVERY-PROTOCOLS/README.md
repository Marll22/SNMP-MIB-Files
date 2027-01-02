# Discovery protocols for network and AV devices

Fingerprints and protocol references for building ServiceNow Discovery patterns and CMDB classifiers. This folder complements the existing SNMP data in [AV-DISCOVERY](../AV-DISCOVERY/README.md). It was prepared on December 31, 2026 from public specifications, vendor documentation and open-source implementations, and extended on January 1, 2027 with AV control and query protocols, game consoles, Ring and Amazon devices, IoT and smart-home devices, building protocols and DHCP fingerprinting. The patterns described here have not been tested against live devices as part of this collection.

## Contents

- [DISCOVERY-FINGERPRINTS.csv](DISCOVERY-FINGERPRINTS.csv) — 1,280 fingerprint rows covering 199 manufacturer labels, plus generic protocol identifiers. 574 rows were added on January 1, 2027.
- Protocol notes added January 1, 2027: [AV control and query protocols](AV-CONTROL-QUERY-PROTOCOLS.md), [game consoles](GAME-CONSOLES.md), [IoT and smart home](IOT-SMART-HOME.md), [DHCP fingerprinting](DHCP-FINGERPRINTING.md), and [building and OT](BUILDING-OT.md).
- [PLATFORMS](PLATFORMS/) — [Crestron](PLATFORMS/Crestron.md), [Dante](PLATFORMS/Dante.md), [Q-SYS](PLATFORMS/Q-SYS.md), [Control4](PLATFORMS/Control4.md), [Sonos](PLATFORMS/Sonos.md), [Apple AirPlay](<PLATFORMS/Apple AirPlay.md>), [Denon and Marantz](PLATFORMS/Denon-Marantz.md), [other AV vendors](<PLATFORMS/Other AV Vendors.md>).
- Platform notes added January 1, 2027: [Extron](PLATFORMS/Extron.md), [Kramer](PLATFORMS/Kramer.md), [Biamp](PLATFORMS/Biamp.md), [Barco](PLATFORMS/Barco.md), [Christie](PLATFORMS/Christie.md), [Epson](PLATFORMS/Epson.md), [NEC](PLATFORMS/NEC.md), [Panasonic](PLATFORMS/Panasonic.md), [Samsung](PLATFORMS/Samsung.md), [LG](PLATFORMS/LG.md), [Sony](PLATFORMS/Sony.md), [NDI](PLATFORMS/NDI.md), [Bluesound](PLATFORMS/Bluesound.md), [Yamaha](PLATFORMS/Yamaha.md), [Roku](PLATFORMS/Roku.md), [Microsoft Xbox](<PLATFORMS/Microsoft Xbox.md>), [Sony PlayStation](<PLATFORMS/Sony PlayStation.md>), [Nintendo](PLATFORMS/Nintendo.md), [Valve Steam](<PLATFORMS/Valve Steam.md>), [Ring](PLATFORMS/Ring.md), [Amazon](PLATFORMS/Amazon.md), [Philips Hue](<PLATFORMS/Philips Hue.md>), [Google Nest](<PLATFORMS/Google Nest.md>), [Shelly](PLATFORMS/Shelly.md), [TP-Link](PLATFORMS/TP-Link.md), [Tuya](PLATFORMS/Tuya.md), and [Belkin WeMo](<PLATFORMS/Belkin WeMo.md>).
- [REFERENCE](REFERENCE/README.md) — unchanged specifications, sample packets and open-source code, with license files.
- [SOURCES.md](SOURCES.md) — source URLs, including sources that could not be retrieved.

## Ports and protocols

| Protocol | Port | Address | Common uses | Details |
| --- | --- | --- | --- | --- |
| mDNS / DNS-SD | UDP 5353 | 224.0.0.251; FF02::FB | AirPlay, Chromecast, Dante, network speakers | [MDNS-DNS-SD.md](MDNS-DNS-SD.md) |
| SSDP / UPnP | UDP 1900 | 239.255.255.250; FF02::C, FF05::C, FF0E::C | DLNA, smart TVs, AV receivers, media servers | [SSDP-UPNP.md](SSDP-UPNP.md) |
| WS-Discovery / ONVIF | UDP 3702 | 239.255.255.250; FF02::C | IP cameras, ONVIF devices, printers, Windows devices | [WS-DISCOVERY-ONVIF.md](WS-DISCOVERY-ONVIF.md) |
| SNMP | UDP 161; traps UDP 162 | Unicast | Inventory, status, monitoring; reads LLDP neighbors from switches | [SNMP.md](SNMP.md) |
| SAP / AES67 | UDP 9875 | 239.255.255.255 (AES67); 224.2.127.254 (global SAP) | Professional audio streams | [SAP-AES67.md](SAP-AES67.md) |
| LLDP | Layer 2, EtherType 0x88CC | 01:80:C2:00:00:0E and other nearest-bridge addresses | Topology and connected devices | [LLDP.md](LLDP.md) |
| SDDP | UDP 1902 | 239.255.255.250 | Control4-compatible AV equipment | [SDDP.md](SDDP.md) |
| Crestron AutoDiscovery | UDP 41794 | Broadcast | Crestron processors, panels and other devices | [Crestron](PLATFORMS/Crestron.md) |
| Crestron CIP / secure CIP | TCP 41794 / 41796 | Unicast | Crestron control sessions | [Crestron](PLATFORMS/Crestron.md) |
| Q-SYS QDP | UDP 2467–2470; unicast 6504 | 224.0.23.175 | Q-SYS Cores and peripherals | [Q-SYS](<PLATFORMS/Q-SYS.md>) |
| AMX beacon | UDP 9131 | 239.255.250.250 | AMX and AMX-compatible devices | [Other AV vendors](<PLATFORMS/Other AV Vendors.md>) |
| Shure SLP | UDP 8427 | 239.255.254.253 | Shure devices | [Other AV vendors](<PLATFORMS/Other AV Vendors.md>) |
| PJLink Class 2 | UDP 4352; control TCP 4352 | Broadcast | Projectors and displays | [Other AV vendors](<PLATFORMS/Other AV Vendors.md>) |
| Onkyo / Pioneer eISCP | UDP and TCP 60128 | Broadcast | AV receivers | [Other AV vendors](<PLATFORMS/Other AV Vendors.md>) |
| PJLink Class 1/2 control | TCP 4352 | Unicast | Manufacturer, product, serial and software queries | [AV control and query protocols](AV-CONTROL-QUERY-PROTOCOLS.md) |
| Extron SIS | TCP, often 23 | Unicast | `I`, `N`, `Q` identity queries | [Extron](PLATFORMS/Extron.md) |
| Kramer Protocol 3000 | TCP 5000 | Unicast | `#MODEL?`, `#SN?`, `#VERSION?` | [Kramer](PLATFORMS/Kramer.md) |
| Crestron console (CTP) | TCP 41795 | Unicast | `ver`, `ver -v` | [Crestron](PLATFORMS/Crestron.md) |
| Biamp Tesira TTP | TCP 23 | Unicast | `DEVICE get deviceInfo` | [Biamp](PLATFORMS/Biamp.md) |
| Q-SYS QRC | TCP 1710 | Unicast | `StatusGet` | [Q-SYS](<PLATFORMS/Q-SYS.md>) |
| Shure command strings | TCP 2202 | Unicast | `< GET ALL >` | [Other AV vendors](<PLATFORMS/Other AV Vendors.md>) |
| Display and projector control | TCP 1515 Samsung MDC; 9761 LG SICP; 1024 Panasonic; 3002 Christie; 3629 Epson; 9090 Barco Pulse; 7142 NEC displays | Unicast | Model, serial and firmware queries | [AV control and query protocols](AV-CONTROL-QUERY-PROTOCOLS.md) |
| NDI | UDP 5353 mDNS; TCP 5959 Discovery Server; TCP 5960 host query | Multicast and unicast | NDI sources | [NDI](PLATFORMS/NDI.md) |
| Roku ECP | SSDP UDP 1900, ST `roku:ecp`; HTTP 8060 | 239.255.255.250 | Serial, model, MAC, software | [Roku](PLATFORMS/Roku.md) |
| Xbox SmartGlass | UDP 5050 | Broadcast, 239.255.255.250, unicast | Console name, UUID, certificate | [Microsoft Xbox](<PLATFORMS/Microsoft Xbox.md>) |
| PlayStation DDP | UDP 987 (PS4); UDP 9302 (PS5) | Unicast or broadcast | host-id, host-name, host-type, system-version | [Sony PlayStation](<PLATFORMS/Sony PlayStation.md>) |
| Steam In-Home Streaming discovery | UDP 27036 | Broadcast 255.255.255.255 | Hostname, OS type, MAC, Steam Deck flag | [Valve Steam](<PLATFORMS/Valve Steam.md>) |
| Matter | TCP/UDP 5540; mDNS `_matterc._udp`, `_matter._tcp` | mDNS | Discriminator, vendor and product ID, device type | [IoT and smart home](IOT-SMART-HOME.md) |
| Thread border router | mDNS `_meshcop._udp` | mDNS | Network name, vendor name, model name | [IoT and smart home](IOT-SMART-HOME.md) |
| TP-Link Kasa discovery | UDP 9999; UDP 20002 and 20004 | Broadcast | get_sysinfo | [TP-Link](PLATFORMS/TP-Link.md) |
| Tuya discovery | UDP 6666, 6667, 7000 | Broadcast | gwId, productKey, version, mac | [Tuya](PLATFORMS/Tuya.md) |
| LIFX LAN protocol | UDP 56700 | Broadcast | Product ID | [IoT and smart home](IOT-SMART-HOME.md) |
| Yeelight discovery | UDP 1982 | 239.255.255.250 | model, fw_ver | [IoT and smart home](IOT-SMART-HOME.md) |
| Belkin WeMo | SSDP UDP 1900; HTTP 49151–49159 | 239.255.255.250 | setup.xml model, serial, MAC | [Belkin WeMo](<PLATFORMS/Belkin WeMo.md>) |
| DHCP | UDP 67/68 | Broadcast | Option 55, 60 and 12 fingerprints | [DHCP fingerprinting](DHCP-FINGERPRINTING.md) |
| NetBIOS / LLMNR | UDP 137 / UDP 5355 | Unicast or multicast | Host names | [DHCP fingerprinting](DHCP-FINGERPRINTING.md) |
| BACnet/IP | UDP 47808 | Broadcast | Who-Is / I-Am, vendor, model, firmware | [Building and OT](BUILDING-OT.md) |
| KNXnet/IP | UDP 3671 | 224.0.23.12 | Search response | [Building and OT](BUILDING-OT.md) |
| Modbus | TCP 502 | Unicast | Read Device Identification | [Building and OT](BUILDING-OT.md) |
| IPP printers | TCP 631; mDNS `_ipp._tcp` | mDNS | TXT `ty`, `usb_MFG`, `usb_MDL` | [IoT and smart home](IOT-SMART-HOME.md) |

## Using this data to build ServiceNow patterns

1. **Collect on each VLAN.** Most of these protocols use link-local multicast or broadcast. Run a MID Server probe or a MID Server script on each AV VLAN, binding to the interface for that VLAN. Check that the MID Server host firewall allows the returning UDP traffic. For passive protocols (SAP, QDP and unsolicited announcements), listen on the protocol's port for long enough to receive an announcement.
2. **Send read-only discovery requests.** Use the queries in each protocol file. Listen passively for SAP and QDP. Retrieve SSDP description XML or, for ONVIF, call `GetDeviceInformation` only when appropriate credentials are available.
3. **Normalize the results.** Store one observation per response with protocol, source IP, service or device type, manufacturer, model, serial number, MAC, firmware, unique identifier and raw attributes. Parse XML by local name, SSDP headers case-insensitively, and SDDP values after removing quotes.
4. **Classify from most specific to least specific.** Load the CSV into a lookup table and apply rules in this order:
   1. Vendor-specific protocol and manufacturer fields, such as a Crestron UDP 41794 response, a QDP `<QDP>` packet, or an SDDP `Manufacturer`.
   2. A combination such as SSDP device type plus UPnP `manufacturer`, or an mDNS service plus a TXT value.
   3. Vendor-specific service types, such as `_sonos._tcp` or `_netaudio-arc._udp`.
   4. Shared capabilities, such as `_airplay._tcp`, `_googlecast._tcp` or `MediaRenderer:1`. Use these only when another field identifies the device type or manufacturer.
   5. MAC vendor prefix, as supporting evidence only.
5. **Correlate before creating CIs.** Combine observations from several protocols for the same physical device. Prefer manufacturer plus serial number, then MAC address, then a stable protocol identifier such as a UPnP UDN or ONVIF endpoint UUID. Use IP address only as a temporary correlation key. Pass reconciled records through the ServiceNow Identification and Reconciliation Engine.
6. **Enrich with existing data.** If SNMP is available, compare the result with [AV-DISCOVERY](../AV-DISCOVERY/AV-SNMP-IDENTIFICATION.csv). Read LLDP neighbor tables from switches to record which switch and port an AV device is connected to.

| Observed identifier | Suggested initial classification | Attributes to extract | `servicenow_class` |
| --- | --- | --- | --- |
| Crestron UDP 41794 response starting with 0x15 | Crestron control processor or AV device, refined by model | Hostname, model, firmware, serial, MAC | `x_2359424_avcmdb_control_proc`; `x_2359424_avcmdb_touch_panel` for TS/TSW panel models |
| `_netaudio-arc._udp` or `_netaudio-cmc._udp` | Networked audio device | Dante `mf`, `model`, CMC `id` | `x_2359424_avcmdb_audio_iface` |
| QDP XML `<QDP>` | QSC Q-SYS Core or peripheral | `n`/`name`, `part_number`, `lan_a_mac`, `lan_a_lldp` | `x_2359424_avcmdb_audio_dsp` for Q-SYS Core; peripherals by part type, such as `x_2359424_avcmdb_camera`, `x_2359424_avcmdb_touch_panel` or `x_2359424_avcmdb_audio_iface` |
| UPnP `ZonePlayer:1` and `Sonos, Inc.` | Sonos speaker | UDN/RINCON, model, serial, firmware, room | `x_2359424_avcmdb_speaker` |
| UPnP manufacturer Denon or Marantz | AV receiver or HEOS speaker | `modelName`, serial, UDN | `x_2359424_avcmdb_amplifier` for AV receivers; `x_2359424_avcmdb_speaker` for HEOS speakers |
| ONVIF `tds:Device` or `dn:NetworkVideoTransmitter` | IP camera or video device | Endpoint UUID, scopes, GetDeviceInformation | `x_2359424_avcmdb_camera` for `dn:NetworkVideoTransmitter`; `x_2359424_avcmdb_surveillance` for NVRs; otherwise blank until the device type is known |
| SDDP `NOTIFY ALIVE` | Class indicated by `Primary-Proxy` and `Type` | `Manufacturer`, `Model` | Class indicated by `Primary-Proxy` and `Type`, such as `JVCKENWOOD:Projector` → `x_2359424_avcmdb_projector` or `sonos:Zoneplayer` → `x_2359424_avcmdb_speaker` |
| SAP announcement with `a=ts-refclk:ptp=...` | Audio stream attached to the originating device | Stream name, multicast address, encoding, PTP clock | Blank for stream announcements; `x_2359424_avcmdb_avoip` only for a device-level AES67 or NMOS node |
| PJLink `%1INF1 ?` / `%2SNUM ?`, Barco Pulse `system.modelname`, Christie `(PNG?)`, NEC projector model request | Projector | Manufacturer, model, serial, software | `x_2359424_avcmdb_projector` |
| Samsung MDC `model?` / `sernum?`, Panasonic `QMN`, Sony `getSystemInformation` | Flat panel display | Model, serial, software | `x_2359424_avcmdb_flat_panel` |
| Extron SIS `I` / `N`, Kramer `#MODEL?` / `#SN?` | Matrix switcher | Matrix size, part number, model, serial | `x_2359424_avcmdb_switcher` |
| Biamp `DEVICE get deviceInfo`, Q-SYS `StatusGet` | Audio DSP | Model, serial, firmware, platform, design | `x_2359424_avcmdb_audio_dsp` |
| Roku `roku:ecp`, Roku `/query/device-info`, Fire TV DIAL, Chromecast `eureka_info`, Apple TV model identifiers | Media player | Serial, model, MAC, software | `x_2359424_avcmdb_media_player` |
| Xbox SmartGlass, PlayStation DDP, Nintendo OUI, Steam discovery | Game console | Name, MAC, system version | Blank: no game-console class is listed in the AV class file |
| Ring or Blink DHCP hostname, Matter, Thread, Hue, Tuya, Kasa, Shelly | IoT or smart-home device | Hostname, MAC, model where available | Blank unless another field identifies an AV device type |
| BACnet I-Am, KNX search, Modbus device identification | Building or OT device | Vendor, model, firmware, instance | Blank |

## CSV columns

`protocol, manufacturer, product_family, identifier_type, identifier_value, notes, source_url, servicenow_class`

- New identifier types added on January 1, 2027 include `query_command`, `dhcp_option_55`, `dhcp_option_60`, `dhcp_hostname`, `dhcp_match`, `dhcp_apple_model`, `tls_cert_subject` and `http_server_header`.
- `servicenow_class` is the full ServiceNow AV CMDB table name, such as `x_2359424_avcmdb_audio_iface`. It is filled only when the identifier reasonably implies a specific AV device type. **A blank value means there is no reliable class**: the row is a generic protocol, a MAC/LLDP definition, a shared capability, a non-AV device, or too ambiguous to classify. Rows with a blank value should not be used on their own to assign a CMDB class. When an observed model identifies a more specific device type, use that model to refine the class.
- `x_2359424_avcmdb_media_player` is used for Roku, Fire TV, Chromecast and Apple TV rows, matching the December 31 rows and the AV Media Player table on the instance. It is not listed in `av_ci_classes.txt`, which contains 82 table names.
- `Generic` means the identifier describes a shared protocol or device function and does not identify a manufacturer.
- A `service_match` or `ssdp_match` value contains several conditions separated by ` ; `; all conditions in that row must match.
- Angle brackets denote variable parts. Example values marked as such in the notes are illustrations.
- GitHub source links are pinned to the commit collected.

| Protocol | CSV rows |
| --- | --- |
| mDNS | 378 |
| MAC | 287 |
| DHCP | 142 |
| SSDP | 113 |
| LLDP | 112 |
| QDP | 32 |
| WS-Discovery | 25 |
| SAP | 15 |
| SDDP | 15 |
| Dante | 10 |
| PJLink | 10 |
| HTTP | 9 |
| TLS certificate | 9 |
| Crestron | 6 |
| Barco Pulse JSON-RPC | 5 |
| Extron SIS | 5 |
| Kramer Protocol 3000 | 5 |
| NDI | 5 |
| Panasonic display control | 5 |
| SNMP | 5 |
| Samsung MDC | 5 |
| Tuya discovery | 5 |
| Biamp Tesira TTP | 4 |
| NEC projector HTTP control | 4 |
| Onkyo eISCP | 4 |
| PlayStation DDP | 4 |
| Roku ECP | 4 |
| Steam In-Home Streaming discovery | 4 |
| TP-Link Kasa discovery | 4 |
| Xbox SmartGlass | 4 |
| BACnet/IP | 3 |
| Crestron console | 3 |
| Yeelight discovery | 3 |
| AMX Beacon | 2 |
| Bluesound BluOS | 2 |
| Christie serial protocol | 2 |
| Google Cast | 2 |
| LG SICP | 2 |
| LIFX LAN protocol | 2 |
| Modbus | 2 |
| Q-SYS QRC | 2 |
| Shure SLP | 2 |
| Sony BRAVIA REST | 2 |
| ADB | 1 |
| AirPlay | 1 |
| Biamp | 1 |
| CoAP | 1 |
| DIAL | 1 |
| Epson ESC/VP21 | 1 |
| KNXnet/IP | 1 |
| LLMNR | 1 |
| MQTT | 1 |
| Matter | 1 |
| NEC display control | 1 |
| NetBIOS | 1 |
| PlayStation Remote Play | 1 |
| Shure command strings | 1 |
| Sony BRAVIA Simple IP | 1 |
| Yamaha Extended Control | 1 |
