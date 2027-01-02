# AV control and query protocols

Control protocols that return identity or status after a device has been found. Use them only as read-only queries. Many of these ports accept control commands as well, so a discovery pattern should send only the query commands listed here. None of these patterns has been tested against live devices as part of this collection.

Service types already recorded in the December 31 collection, such as PJLink UDP search, are not repeated here. The rows added on January 1, 2027 are the query commands and ports.

| Protocol | Transport | Identity queries | What comes back | Details |
| --- | --- | --- | --- | --- |
| PJLink Class 1/2 | TCP 4352 | `%1INF1 ?`, `%1INF2 ?`, `%1INFO ?`, `%1NAME ?`, `%1CLSS ?`, `%2SNUM ?`, `%2SVER ?` | Manufacturer, product name, other info, name, class, serial, software version | [PJLink specification 2.10](https://pjlink.jbmia.or.jp/english/data_cl2/PJLink_5-1.pdf) |
| Extron SIS | TCP, often 23 | `I`, `N`, `Q`, `0Q` | Matrix size, part number, firmware | [Extron](PLATFORMS/Extron.md) |
| Kramer Protocol 3000 | TCP 5000 | `#MODEL?`, `#VERSION?`, `#PROT-VER?`, `#SN?` | Model, firmware, protocol version, serial | [Kramer](PLATFORMS/Kramer.md) |
| Crestron console | TCP 41795 (CTP) | `ver`, `ver -v` | Firmware version; all firmware versions | [Crestron](PLATFORMS/Crestron.md) |
| Biamp Tesira TTP | TCP 23 | `DEVICE get serialNumber`, `DEVICE get deviceInfo`, `DEVICE get networkStatus` | Serial, model, revision, firmware, IP, hostname | [Biamp](PLATFORMS/Biamp.md) |
| Q-SYS QRC | TCP 1710 | `StatusGet` | Platform, state, design name and code | [Q-SYS](<PLATFORMS/Q-SYS.md>) |
| Shure command strings | TCP 2202 | `< GET ALL >` | MODEL, SERIAL_NUM, FW_VER | [Other AV vendors](<PLATFORMS/Other AV Vendors.md>) |
| Barco Pulse | TCP 9090, JSON-RPC 2.0 | `property.get` for `system.modelname`, `system.serialnumber`, `system.articlenumber`, `firmware.firmwareversion` | Model, serial, article number, firmware | [Barco](PLATFORMS/Barco.md) |
| Christie serial protocol | TCP 3002 | `(PNG?)` | Projector type code and software version | [Christie](PLATFORMS/Christie.md) |
| NEC projector HTTP control | HTTP `/IsapiExtPj.dll` | `00 85 00 00 01 04`, `00 BF 00 00 02 01 06`, `03 B0 00 00 02 9A 00` | Model name, serial, MAC | [NEC](PLATFORMS/NEC.md) |
| Epson ESC/VP21 | TCP 3629 | ESC/VP.net handshake, then ASCII commands | Model-dependent | [Epson](PLATFORMS/Epson.md) |
| Panasonic display control | TCP 1024 | `QID`, `QMN`, `QRV` | Model, model name, software version | [Panasonic](PLATFORMS/Panasonic.md) |
| Samsung MDC | TCP 1515 | `model?`, `sernum?`, `software?`, `screensize?` | Model, serial, software, screen size | [Samsung](PLATFORMS/Samsung.md) |
| LG SICP | TCP 9761 | `<command> <setId hex> <data>\r` | Status values; no serial query confirmed | [LG](PLATFORMS/LG.md) |
| Sony BRAVIA REST / Simple IP | HTTP `/sony/system`; TCP 20060 | `getSystemInformation` | Name, model, language | [Sony](PLATFORMS/Sony.md) |
| NDI | mDNS UDP 5353; TCP 5959, 5960 | Discovery Server or host query | NDI source names | [NDI](PLATFORMS/NDI.md) |
| Bluesound BluOS | HTTP 11000 | `GET /SyncStatus` | modelName, brand, name, mac | [Bluesound](PLATFORMS/Bluesound.md) |
| Yamaha Extended Control | HTTP | `GET /YamahaExtendedControl/v1/system/getDeviceInfo` | model_name, device_id, system_version | [Yamaha](PLATFORMS/Yamaha.md) |
| Roku ECP | SSDP `roku:ecp`; HTTP 8060 | `GET /query/device-info` | Serial, model, MAC, software | [Roku](PLATFORMS/Roku.md) |
| AirPlay | RTSP | `GET /info` | deviceID (MAC), model, manufacturer, name | [Apple AirPlay](<PLATFORMS/Apple AirPlay.md>) |
| Google Cast | HTTP 8008 | `GET /setup/eureka_info` | device_info, including manufacturer, and name | [Google Nest](<PLATFORMS/Google Nest.md>) |

## PJLink greeting

After the TCP connection to port 4352 opens, the device sends `PJLINK 0` when authentication is off, or `PJLINK 1` followed by a random number when authentication is on. Class 2 adds the serial number (`%2SNUM ?`) and software version (`%2SVER ?`) queries. `%1CLSS ?` reports whether the device implements Class 1 or Class 2.

## Gaps

- Sony ADCP projector protocol manuals returned HTTP 403, so ADCP command bytes are not included.
- Epson serial-number query (`SNO?`) was not confirmed from a retrieved source. Only the ESC/VP.net port and handshake requirement are recorded.
- Christie serial-number query was not found in the TruLife+ serial command reference. `(PNG?)` gives type and software version.
- Crestron serial-number console command was not confirmed; the Reddit thread returned HTTP 403.
- LG, Sharp and NEC display identity queries were not confirmed. Ports are recorded where a source gave them.
- HDBaseT has no separate discovery protocol in the sources collected. Panasonic displays expose an HDBaseT receiver firmware version through `QRV:HBT`.
- Sharp default control port was not confirmed from the collected module source.
