# Masterclock, Brandywine, Juice Goose, and remaining venue follow-ups

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are recorded only when a checked source published them. Pull request #14 head `bcfbd648` was unchanged during this pass.

## Masterclock

See `Masterclock.md`. Serial is `1.3.6.1.4.1.45561.1.1.1.51`, model is `.1.1.1.52`, and firmware is `.1.1.1.50`.

## Brandywine Communications

See `Brandywine.md`. Serial is `1.3.6.1.4.1.18954.500.1.3`.

## Juice Goose

See `Juice-Goose.md`. The SNMP manual prints relay OID `1.3.6.4.47857.101.1`.

## DTEN D7 and D7X Windows

- PEN: no DTEN PEN was found in the IANA file checked.
- Notes: The DTEN help article says D7 and D7X Windows use the Windows SNMP service. Supported versions named there are SNMPv1 and SNMPv2c. The setup steps set read-only community `public` and read-write community `private`. The article lists standard MIB-II, IF-MIB, IP-MIB, and HOST-RESOURCES-MIB. It does not publish a DTEN sysObjectID or a private MIB. The article also says the Windows SNMP service on these products does not support SNMPv3.
- Source: https://www.dten.com/help/articles/dten-windows-os-system-snmp-service/

## Zero Density, Notch, VuWall, Userful, and Watchfire

- Zero Density Reality Engine: Hardware Monitor uses Prometheus. RealityHub exposes engine status through a REST API. The checked pages do not mention SNMP. No Zero Density PEN was found.
- Notch: the devices and protocols page lists Art-Net, OSC, NDI, and an HTTP API. It does not list SNMP.
- VuWall TRx: the TRx 3.13 user guide documents a REST API and scripting. The fetched guide text does not mention SNMP. No VuWall PEN was found.
- Userful: the searches checked did not find a Userful MIB or PEN.
- Watchfire: the dealer resource guide describes Ignite software. No Watchfire MIB or PEN was found. Do not classify Watchfire signs from Daktronics NTCIP OIDs unless a walk shows that tree.

## Strand NEO, Compulite Vibe, Coda Audio LINUS, and Dorrough

- Strand NEO: the NEO PC manual has a checkbox to enable SNMP event messages and a field for the SNMP host. The checked manual text does not print numeric OIDs or a MIB filename. No Strand Lighting PEN was found. IANA lists Strandbygaard as PEN 24193 and Strand Psychiatric Associates as PEN 64453. Those registrants are different organizations.
- Compulite Vibe: the network chapter lists Art-Net, sACN, and the Compulite VC protocol. The checked chapter does not mention SNMP.
- Coda Audio LINUS: older amplifiers use ASCII UDP commands on port 3000. LINUS6.4 and V-Series use JSON UDP commands on port 6791. `get_device_info` returns model, serial, MAC, and software version. The checked protocol pages do not mention SNMP. No Coda Audio PEN was found.
- Dorrough loudness monitors: the product history and catalog pages checked describe analog and LED meters. No Dorrough PEN or MIB was found.

## TouchDesigner, MadMapper, Millumin, Isadora, Elite Screens, Premier Mounts, Gepco, and Ghielmetti

- TouchDesigner: Derivative documents OSC, TCP, UDP, MQTT, and WebSockets. The network protocol pages checked do not list a native SNMP agent. The community iTAT asset runs Telegraf and exposes an HTTP API.
- MadMapper: live-performance documentation describes OSC, OSCQuery, Art-Net, and sACN. The checked page does not mention SNMP.
- Millumin: device documentation describes OSC, OSCQuery, Art-Net, sACN, and USB DMX. The checked pages do not mention SNMP.
- Isadora: TroikaTronix specifications list OSC, MIDI, serial, TCP/IP, and PJLink. The cueing page also lists DMX, Art-Net, MTC, and MSC. The checked pages do not mention SNMP. IANA lists Troika Management Services as PEN 2274 and Troika Networks as PEN 3981. Those registrants are different organizations.
- Elite Screens: Starling 2 lists IR, RF, 5-12 V trigger, and RS-232. The Evanesce manual prints RS-485 at 2400 8N1 and hex up/stop/down codes. The dry-contact sheet documents relay wiring. The checked pages do not mention SNMP. IANA lists Elitecore Technologies under a different name; do not use that PEN for Elite Screens.
- Premier Mounts: the product pages checked describe passive display mounts, carts, and stands. No Premier Mounts PEN was found. Premier Network Co., Ltd. / Ubiquoss PEN 7800 is a different registrant.
- Gepco: Belden lists Gepco as broadcast and commercial AV cable. The checked product page does not publish an SNMP MIB.
- Ghielmetti: catalog pages describe passive patch panels. GKVE electronic patchbays list RS-485 and LAN. GDP 1132 Dante monitoring is described as front-panel or web-browser control. The checked pages do not mention SNMP.

## ServiceNow use

Add SNMP System OID rows only for values a walk confirms. For Masterclock and Brandywine, collect serial and firmware from the private identity objects after classification. For DTEN Windows units, classify from the Windows sysObjectID and sysDescr returned by the device, not from a DTEN enterprise number. Do not add SNMP classifiers for the negative findings in this note.
