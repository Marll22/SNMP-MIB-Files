# LLDP (Layer 2)

[Back to overview](README.md)

## Discovery

LLDP (IEEE 802.1AB) devices periodically send Ethernet frames directly to their neighbors. There is no discovery query.

| Field | Value |
| --- | --- |
| EtherType | 0x88CC |
| Nearest bridge | 01:80:C2:00:00:0E — the usual destination; not forwarded by a bridge |
| Nearest non-TPMR bridge | 01:80:C2:00:00:03 |
| Nearest customer bridge | 01:80:C2:00:00:00 |

Because ordinary LLDP stops at the directly connected switch, a MID Server normally sees only its own switch port. To inventory AV endpoints, poll the access switches over SNMP for their LLDP neighbor table, or capture on a mirror port.

## Frame and TLV format

The Ethernet header is followed by TLVs. Each TLV starts with two bytes: a 7-bit type and a 9-bit length. Chassis ID, Port ID and TTL come first, in that order, followed by optional TLVs and an End of LLDPDU TLV.

| Identifier | Notes | Source |
| --- | --- | --- |
| `TLV 0` | End of LLDPDU | [source](<https://github.com/wireshark/wireshark/blob/4819c69dff9f19833895046b439ac7758f1fcb61/epan/dissectors/packet-lldp.c>) |
| `TLV 1` | Chassis Id | [source](<https://github.com/wireshark/wireshark/blob/4819c69dff9f19833895046b439ac7758f1fcb61/epan/dissectors/packet-lldp.c>) |
| `TLV 2` | Port Id | [source](<https://github.com/wireshark/wireshark/blob/4819c69dff9f19833895046b439ac7758f1fcb61/epan/dissectors/packet-lldp.c>) |
| `TLV 3` | Time to Live | [source](<https://github.com/wireshark/wireshark/blob/4819c69dff9f19833895046b439ac7758f1fcb61/epan/dissectors/packet-lldp.c>) |
| `TLV 4` | Port Description | [source](<https://github.com/wireshark/wireshark/blob/4819c69dff9f19833895046b439ac7758f1fcb61/epan/dissectors/packet-lldp.c>) |
| `TLV 5` | System Name | [source](<https://github.com/wireshark/wireshark/blob/4819c69dff9f19833895046b439ac7758f1fcb61/epan/dissectors/packet-lldp.c>) |
| `TLV 6` | System Description | [source](<https://github.com/wireshark/wireshark/blob/4819c69dff9f19833895046b439ac7758f1fcb61/epan/dissectors/packet-lldp.c>) |
| `TLV 7` | System Capabilities | [source](<https://github.com/wireshark/wireshark/blob/4819c69dff9f19833895046b439ac7758f1fcb61/epan/dissectors/packet-lldp.c>) |
| `TLV 8` | Management Address | [source](<https://github.com/wireshark/wireshark/blob/4819c69dff9f19833895046b439ac7758f1fcb61/epan/dissectors/packet-lldp.c>) |
| `TLV 127` | Organization Specific | [source](<https://github.com/wireshark/wireshark/blob/4819c69dff9f19833895046b439ac7758f1fcb61/epan/dissectors/packet-lldp.c>) |

- Chassis ID subtypes: 0 = Reserved; 1 = Chassis component; 2 = Interface alias; 3 = Port component; 4 = MAC address; 5 = Network address; 6 = Interface name; 7 = Locally assigned.
- Port ID subtypes: 0 = Reserved; 1 = Interface alias; 2 = Port component; 3 = MAC address; 4 = Network address; 5 = Interface name; 6 = Agent circuit Id; 7 = Locally assigned.
- System capabilities (TLV 7) contains supported and enabled bit fields. Bit masks include 0x0001 other, 0x0002 repeater, 0x0004 bridge, 0x0008 WLAN access point, 0x0010 router, 0x0020 telephone, 0x0040 DOCSIS cable device and 0x0080 station only.
- Management address (TLV 8) starts with an address-length byte, an address-family subtype and the address, followed by interface numbering and an optional OID.
- Organization-specific TLVs (TLV 127) start with a 3-byte OUI and a 1-byte subtype.

Illustrative frame constructed for this document (not a packet capture):

```text
01 80 c2 00 00 0e 00 10 7f 00 00 01 88 cc 02 07 04 00 10 7f 00 00 01 04 05 05 65 74 68 30 06 02 00 78 0a 0e 41 56 2d 52 6f 6f 6d 2d 44 65 76 69 63 65 00 00
```

It contains destination `01:80:c2:00:00:0e`, source `00:10:7f:00:00:01`, EtherType `88cc`, a MAC chassis ID, port `eth0`, TTL 120 seconds, system name `AV-Room-Device` and the end TLV.

## Reading LLDP from switches with SNMP

From the IEEE 802.1AB-2005 LLDP-MIB. The newer revision of the MIB defines a different root, so check which MIB the switch implements.

| OID | Object |
| --- | --- |
| 1.0.8802.1.1.2.1.4.1.1.4 | lldpRemChassisIdSubtype |
| 1.0.8802.1.1.2.1.4.1.1.5 | lldpRemChassisId |
| 1.0.8802.1.1.2.1.4.1.1.6 | lldpRemPortIdSubtype |
| 1.0.8802.1.1.2.1.4.1.1.7 | lldpRemPortId |
| 1.0.8802.1.1.2.1.4.1.1.8 | lldpRemPortDesc |
| 1.0.8802.1.1.2.1.4.1.1.9 | lldpRemSysName |
| 1.0.8802.1.1.2.1.4.1.1.10 | lldpRemSysDesc |
| 1.0.8802.1.1.2.1.4.1.1.11 | lldpRemSysCapSupported |
| 1.0.8802.1.1.2.1.4.1.1.12 | lldpRemSysCapEnabled |

The remote table index is `lldpRemTimeMark.lldpRemLocalPortNum.lldpRemIndex`. Management addresses are in `lldpRemManAddrTable`.

## Organizational and vendor TLVs

LLDP-MED (OUI `00-12-BB`) carries the most useful inventory fields: hardware, firmware and software revisions, serial number, manufacturer, model and asset ID.

| Manufacturer | Identifier | Notes | Source |
| --- | --- | --- | --- |
| Avaya | `TLV 127 ; OUI 00-40-0D` | Avaya | [source](<https://github.com/wireshark/wireshark/blob/4819c69dff9f19833895046b439ac7758f1fcb61/epan/dissectors/packet-lldp.c>) |
| Extreme Networks | `TLV 127 ; OUI 00-04-0D` | Avaya Extreme access point | [source](<https://github.com/wireshark/wireshark/blob/4819c69dff9f19833895046b439ac7758f1fcb61/epan/dissectors/packet-lldp.c>) |
| Extreme Networks | `TLV 127 ; OUI D8-84-66` | Avaya Extreme Fabric | [source](<https://github.com/wireshark/wireshark/blob/4819c69dff9f19833895046b439ac7758f1fcb61/epan/dissectors/packet-lldp.c>) |
| Cisco | `TLV 127 ; OUI 00-01-42` | Cisco | [source](<https://github.com/wireshark/wireshark/blob/4819c69dff9f19833895046b439ac7758f1fcb61/epan/dissectors/packet-lldp.c>) |
| Generic | `TLV 127 ; OUI 00-1B-21` | Data Center Bridging Capabilities Exchange Protocol | [source](<https://github.com/wireshark/wireshark/blob/4819c69dff9f19833895046b439ac7758f1fcb61/epan/dissectors/packet-lldp.c>) |
| Hytec | `TLV 127 ; OUI 30-B2-16` | Hytec Geraetebau GmbH | [source](<https://github.com/wireshark/wireshark/blob/4819c69dff9f19833895046b439ac7758f1fcb61/epan/dissectors/packet-lldp.c>) |
| Generic | `TLV 127 ; OUI 00-00-5E` | the IANA | [source](<https://github.com/wireshark/wireshark/blob/4819c69dff9f19833895046b439ac7758f1fcb61/epan/dissectors/packet-lldp.c>) |
| Generic | `TLV 127 ; OUI 00-80-C2` | IEEE 802.1 Committee | [source](<https://github.com/wireshark/wireshark/blob/4819c69dff9f19833895046b439ac7758f1fcb61/epan/dissectors/packet-lldp.c>) |
| Generic | `TLV 127 ; OUI 00-1B-3F` | IEEE 802.1 Qbg | [source](<https://github.com/wireshark/wireshark/blob/4819c69dff9f19833895046b439ac7758f1fcb61/epan/dissectors/packet-lldp.c>) |
| Generic | `TLV 127 ; OUI 00-12-0F` | IEEE 802.3 | [source](<https://github.com/wireshark/wireshark/blob/4819c69dff9f19833895046b439ac7758f1fcb61/epan/dissectors/packet-lldp.c>) |
| Generic | `TLV 127 ; OUI 00-12-BB` | Media (TIA TR-41 Committee) | [source](<https://github.com/wireshark/wireshark/blob/4819c69dff9f19833895046b439ac7758f1fcb61/epan/dissectors/packet-lldp.c>) |
| Generic | `TLV 127 ; OUI 00-21-6C` | ODVA | [source](<https://github.com/wireshark/wireshark/blob/4819c69dff9f19833895046b439ac7758f1fcb61/epan/dissectors/packet-lldp.c>) |
| Generic | `TLV 127 ; OUI A4-23-05` | Open Networking Laboratory (ONOS) | [source](<https://github.com/wireshark/wireshark/blob/4819c69dff9f19833895046b439ac7758f1fcb61/epan/dissectors/packet-lldp.c>) |
| Generic | `TLV 127 ; OUI 00-0E-CF` | PROFIBUS Nutzerorganisation e.V. | [source](<https://github.com/wireshark/wireshark/blob/4819c69dff9f19833895046b439ac7758f1fcb61/epan/dissectors/packet-lldp.c>) |

All subtype values are listed in [DISCOVERY-FINGERPRINTS.csv](DISCOVERY-FINGERPRINTS.csv) under protocol `LLDP`. Other vendors may send custom TLVs that these dissectors do not decode; capture the raw OUI and subtype in that case.

Q-SYS devices also report their LLDP neighbor in the QDP fields `lan_a_lldp` and `lan_b_lldp`, in the form `<switch MAC>+<port>`. See [Q-SYS](PLATFORMS/Q-SYS.md).

## MAC prefixes

MAC prefixes can support classification when combined with LLDP system descriptions or another protocol. They are not unique proof of the device type.

| Manufacturer | Identifier | Notes | Source |
| --- | --- | --- | --- |
| Crestron | `C4:42:68` | IEEE registration: CRESTRON ELECTRONICS, INC.. Supporting evidence only; Dante modules often use the Audinate prefix. | [source](<https://standards-oui.ieee.org/oui/oui.csv>) |
| Crestron | `00:10:7F` | IEEE registration: CRESTRON ELECTRONICS, INC.. Supporting evidence only; Dante modules often use the Audinate prefix. | [source](<https://standards-oui.ieee.org/oui/oui.csv>) |
| Crestron | `94:88:35` | IEEE registration: CRESTRON ELECTRONICS, INC.. Supporting evidence only; Dante modules often use the Audinate prefix. | [source](<https://standards-oui.ieee.org/oui/oui.csv>) |
| Audinate | `00:1D:C1` | IEEE registration: Audinate Pty L. Supporting evidence only; Dante modules often use the Audinate prefix. | [source](<https://standards-oui.ieee.org/oui/oui.csv>) |
| QSC | `58:85:6E` | IEEE registration: QSC AG. Supporting evidence only; Dante modules often use the Audinate prefix. | [source](<https://standards-oui.ieee.org/oui/oui.csv>) |
| QSC | `00:60:74` | IEEE registration: QSC LLC. Supporting evidence only; Dante modules often use the Audinate prefix. | [source](<https://standards-oui.ieee.org/oui/oui.csv>) |
| Control4 | `00:0F:FF` | IEEE registration: Control4. Supporting evidence only; Dante modules often use the Audinate prefix. | [source](<https://standards-oui.ieee.org/oui/oui.csv>) |
| Sonos | `00:04:3C` | IEEE registration: SONOS Co., Ltd.. Supporting evidence only; Dante modules often use the Audinate prefix. | [source](<https://standards-oui.ieee.org/oui/oui.csv>) |
| Sonos | `78:28:CA` | IEEE registration: Sonos, Inc.. Supporting evidence only; Dante modules often use the Audinate prefix. | [source](<https://standards-oui.ieee.org/oui/oui.csv>) |
| Sonos | `54:2A:1B` | IEEE registration: Sonos, Inc.. Supporting evidence only; Dante modules often use the Audinate prefix. | [source](<https://standards-oui.ieee.org/oui/oui.csv>) |
| Sonos | `F0:F6:C1` | IEEE registration: Sonos, Inc.. Supporting evidence only; Dante modules often use the Audinate prefix. | [source](<https://standards-oui.ieee.org/oui/oui.csv>) |
| Sonos | `60:F6:20` | IEEE registration: Sonos Inc.. Supporting evidence only; Dante modules often use the Audinate prefix. | [source](<https://standards-oui.ieee.org/oui/oui.csv>) |
| Sonos | `34:7E:5C` | IEEE registration: Sonos, Inc.. Supporting evidence only; Dante modules often use the Audinate prefix. | [source](<https://standards-oui.ieee.org/oui/oui.csv>) |
| Sonos | `00:0E:58` | IEEE registration: Sonos, Inc.. Supporting evidence only; Dante modules often use the Audinate prefix. | [source](<https://standards-oui.ieee.org/oui/oui.csv>) |
| Sonos | `00:08:FB` | IEEE registration: SonoSite, Inc.. Supporting evidence only; Dante modules often use the Audinate prefix. | [source](<https://standards-oui.ieee.org/oui/oui.csv>) |
| Sonos | `74:CA:60` | IEEE registration: Sonos, Inc.. Supporting evidence only; Dante modules often use the Audinate prefix. | [source](<https://standards-oui.ieee.org/oui/oui.csv>) |
| Sonos | `38:42:0B` | IEEE registration: Sonos, Inc.. Supporting evidence only; Dante modules often use the Audinate prefix. | [source](<https://standards-oui.ieee.org/oui/oui.csv>) |
| Sonos | `80:4A:F2` | IEEE registration: Sonos, Inc.. Supporting evidence only; Dante modules often use the Audinate prefix. | [source](<https://standards-oui.ieee.org/oui/oui.csv>) |
| Sonos | `F8:5C:24` | IEEE registration: Sonos Inc.. Supporting evidence only; Dante modules often use the Audinate prefix. | [source](<https://standards-oui.ieee.org/oui/oui.csv>) |
| Sonos | `94:9F:3E` | IEEE registration: Sonos, Inc.. Supporting evidence only; Dante modules often use the Audinate prefix. | [source](<https://standards-oui.ieee.org/oui/oui.csv>) |
| Sonos | `48:A6:B8` | IEEE registration: Sonos, Inc.. Supporting evidence only; Dante modules often use the Audinate prefix. | [source](<https://standards-oui.ieee.org/oui/oui.csv>) |
| Sonos | `C4:38:75` | IEEE registration: Sonos, Inc.. Supporting evidence only; Dante modules often use the Audinate prefix. | [source](<https://standards-oui.ieee.org/oui/oui.csv>) |
| Sonos | `5C:AA:FD` | IEEE registration: Sonos, Inc.. Supporting evidence only; Dante modules often use the Audinate prefix. | [source](<https://standards-oui.ieee.org/oui/oui.csv>) |
| Sonos | `B8:E9:37` | IEEE registration: Sonos, Inc.. Supporting evidence only; Dante modules often use the Audinate prefix. | [source](<https://standards-oui.ieee.org/oui/oui.csv>) |
| D&M Holdings | `00:05:CD` | IEEE registration: D&M Holdings Inc.. Supporting evidence only; Dante modules often use the Audinate prefix. | [source](<https://standards-oui.ieee.org/oui/oui.csv>) |
| D&M Holdings | `8C:A9:6F` | IEEE registration: D&M Holdings Inc.. Supporting evidence only; Dante modules often use the Audinate prefix. | [source](<https://standards-oui.ieee.org/oui/oui.csv>) |
| D&M Holdings | `00:06:78` | IEEE registration: D&M Holdings Inc.. Supporting evidence only; Dante modules often use the Audinate prefix. | [source](<https://standards-oui.ieee.org/oui/oui.csv>) |
| Extron | `00:05:A6` | IEEE registration: Extron Electronics. Supporting evidence only; Dante modules often use the Audinate prefix. | [source](<https://standards-oui.ieee.org/oui/oui.csv>) |
| Yamaha | `AC:44:F2` | IEEE registration: YAMAHA CORPORATION. Supporting evidence only; Dante modules often use the Audinate prefix. | [source](<https://standards-oui.ieee.org/oui/oui.csv>) |
| Yamaha | `00:A0:DE` | IEEE registration: YAMAHA CORPORATION. Supporting evidence only; Dante modules often use the Audinate prefix. | [source](<https://standards-oui.ieee.org/oui/oui.csv>) |
| Yamaha | `F4:D5:80` | IEEE registration: YAMAHA CORPORATION. Supporting evidence only; Dante modules often use the Audinate prefix. | [source](<https://standards-oui.ieee.org/oui/oui.csv>) |
| Biamp | `78:45:01` | IEEE registration: Biamp Systems. Supporting evidence only; Dante modules often use the Audinate prefix. | [source](<https://standards-oui.ieee.org/oui/oui.csv>) |
| Shure | `D8:34:EE` | IEEE registration: SHURE INCORPORATED. Supporting evidence only; Dante modules often use the Audinate prefix. | [source](<https://standards-oui.ieee.org/oui/oui.csv>) |
| Shure | `00:0E:DD` | IEEE registration: SHURE INCORPORATED. Supporting evidence only; Dante modules often use the Audinate prefix. | [source](<https://standards-oui.ieee.org/oui/oui.csv>) |
| Sennheiser | `00:16:94` | IEEE registration: Sennheiser Communications A/S. Supporting evidence only; Dante modules often use the Audinate prefix. | [source](<https://standards-oui.ieee.org/oui/oui.csv>) |
| Sennheiser | `00:1B:66` | IEEE registration: Sennheiser electronic GmbH & Co. KG. Supporting evidence only; Dante modules often use the Audinate prefix. | [source](<https://standards-oui.ieee.org/oui/oui.csv>) |
| Blackmagic Design | `7C:2E:0D` | IEEE registration: Blackmagic Design. Supporting evidence only; Dante modules often use the Audinate prefix. | [source](<https://standards-oui.ieee.org/oui/oui.csv>) |
| Axis | `B8:A4:4F` | IEEE registration: Axis Communications AB. Supporting evidence only; Dante modules often use the Audinate prefix. | [source](<https://standards-oui.ieee.org/oui/oui.csv>) |
| Axis | `00:40:8C` | IEEE registration: Axis Communications AB. Supporting evidence only; Dante modules often use the Audinate prefix. | [source](<https://standards-oui.ieee.org/oui/oui.csv>) |
| Axis | `E8:27:25` | IEEE registration: Axis Communications AB. Supporting evidence only; Dante modules often use the Audinate prefix. | [source](<https://standards-oui.ieee.org/oui/oui.csv>) |
| Axis | `AC:CC:8E` | IEEE registration: Axis Communications AB. Supporting evidence only; Dante modules often use the Audinate prefix. | [source](<https://standards-oui.ieee.org/oui/oui.csv>) |

## Commands

```bash
tcpdump -n -e -s0 -i <interface> 'ether proto 0x88cc'
sudo lldpctl
lldpctl -f json
snmpwalk -v2c -c <community> <switch> 1.0.8802.1.1.2.1.4.1.1
```

## Tools and specifications

- [IEEE LLDP-MIB (802.1AB-2005)](<https://www.ieee802.org/1/files/public/MIBs/LLDP-MIB-200505060000Z.mib>)
- [IEEE MAC address registry (MA-L)](<https://standards-oui.ieee.org/oui/oui.csv>)
- [wireshark/wireshark](<https://github.com/wireshark/wireshark/tree/4819c69dff9f19833895046b439ac7758f1fcb61>) — epan/dissectors/packet-lldp.c; display filter lldp.
- [lldpd/lldpd](<https://github.com/lldpd/lldpd/tree/56435e3b6f540ec8fbd74caa4f9193507cd00c48>) — LLDP daemon with lldpcli/lldpctl; also supports other neighbor discovery protocols.
