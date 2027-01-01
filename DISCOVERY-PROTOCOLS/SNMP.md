# SNMP (UDP 161/162)

[Back to overview](README.md)

## Existing repository data

This repository already contains the SNMP material. Use these existing folders rather than duplicating it here:

- [AV-DISCOVERY/README.md](../AV-DISCOVERY/README.md) — AV-specific SNMP identification notes.
- [AV-DISCOVERY/AV-SNMP-IDENTIFICATION.csv](../AV-DISCOVERY/AV-SNMP-IDENTIFICATION.csv) — 2,215 rows covering 1,447 manufacturer labels at the time this folder was prepared, with sysObjectID, sysDescr, model, serial, firmware and MAC OIDs.
- [OID/](../OID/) — OIDs organized by manufacturer.
- [AV-MANUFACTURERS.md](../AV-MANUFACTURERS.md) — manufacturer naming reference.
- Manufacturer folders under `#` and `A`–`Z` — MIB files.

| Manufacturer label match | Existing rows | PEN recorded |
| --- | --- | --- |
| Crestron | 7 | 3212 |
| Audinate | 3 | 31682 |
| QSC | 4 | 1536 in the stored MIB; 1531 in IANA for QSC Audio Products |
| Control4 | 2 | 35177 |
| Sonos | 1 | 44974 |
| Apple | 1 | 63 |
| Denon | 1 | Not recorded |
| Marantz | 1 | Not recorded |

## How SNMP combines with the other protocols

Managers query agents on UDP 161; agents send traps and informs to UDP 162. Read the standard system objects first:

| OID | Object |
| --- | --- |
| 1.3.6.1.2.1.1.1.0 | sysDescr |
| 1.3.6.1.2.1.1.2.0 | sysObjectID |
| 1.3.6.1.2.1.1.3.0 | sysUpTime |
| 1.3.6.1.2.1.1.5.0 | sysName |
| 1.3.6.1.2.1.1.6.0 | sysLocation |

Use mDNS, SSDP, WS-Discovery, SDDP, Crestron or QDP results to find devices and suggest a class, then query SNMP if the device supports it and credentials exist. Many consumer AV devices do not provide SNMP. Some devices report a generic operating-system sysObjectID, in which case the other protocols can distinguish the actual product.

For topology, read the LLDP neighbor table from access switches. OID columns are listed in [LLDP.md](LLDP.md).

## Tools and specifications

- [RFC 3411 — SNMP architecture](<https://www.rfc-editor.org/rfc/rfc3411.txt>)
- [RFC 3416 — SNMP protocol operations](<https://www.rfc-editor.org/rfc/rfc3416.txt>)
- [RFC 3418 — SNMP MIB, including the system group](<https://www.rfc-editor.org/rfc/rfc3418.txt>)
- [RFC 2737 — Entity MIB](<https://www.rfc-editor.org/rfc/rfc2737.txt>)
- [nmap/nmap](<https://github.com/nmap/nmap/tree/8a229adbab13afbcbc0ccdc3d67091392ae92031>) — snmp-info.nse and snmp-sysdescr.nse.
- [wireshark/wireshark](<https://github.com/wireshark/wireshark/tree/4819c69dff9f19833895046b439ac7758f1fcb61>) — epan/dissectors/packet-snmp.c; display filter snmp.
