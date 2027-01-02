# Q-SYS (QSC)

[Back to overview](../README.md)

## Discovery

QSC documents Q-SYS Device Discovery Protocol (QDP) as multicast UDP to `224.0.23.175` on ports `2467–2470`, plus unicast on port `6504`. Community tools observe periodic XML announcements, roughly once per second, on port `2467`. One community document describes 6504 as the source port of announcements.

A listener only needs to join the multicast group on the correct interface and listen for a few seconds. Enable IGMP between the listener and the devices if multicast must pass through switches that use IGMP snooping.

## Example packets

Peripheral announcement:

```xml
<QDP>
  <device>
    <n>device-hostname</n>
    <type>lcqln</type>
    <platform>lcqln</platform>
    <part_number>QIO-ML2x2</part_number>
    <ref>device.ioframe.hostname</ref>
    <is_virtual>false</is_virtual>
    <lan_a_mac>00:60:74:xx:xx:xx</lan_a_mac>
    <lan_a_ip>192.168.1.100</lan_a_ip>
    <lan_b_ip></lan_b_ip>
    <aux_a_ip></aux_a_ip>
    <aux_b_ip></aux_b_ip>
    <lan_a_lldp>14:ab:ec:35:e1:7c+22</lan_a_lldp>
    <web_cfg_url>https://192.168.1.100/</web_cfg_url>
    <id_mode>0</id_mode>
    <hw_rev>0.0</hw_rev>
  </device>
</QDP>
```

Core control announcement, linked to a device by `device_ref`:

```xml
<QDP>
  <control>
    <ref>control.core.my-qsys-core</ref>
    <role>Primary</role>
    <device_ref>device.core.my-qsys-core</device_ref>
    <design_pretty>My Show Design</design_pretty>
    <primary>1</primary>
    <redundant>0</redundant>
  </control>
</QDP>
```

Query reported by a community implementation:

```xml
<QDP>
  <query_ref>control.*.* </query_ref>
  <query_ref>device.ioframe.*</query_ref>
</QDP>
```

Another public fixture, described as coming from a real Core, contains both `control` and `device` elements in one packet and uses `name` instead of `n`: [QSysDiscoveryTool test fixture](../REFERENCE/q-sys/QSysDiscoveryTool/test_parser.py). Some firmware inserts newlines inside XML text, so trim whitespace from every value.

## Other Q-SYS ports

| Port | Use |
| --- | --- |
| UDP 3702, 239.255.255.250 | WS-Discovery for Q-SYS cameras |
| UDP 5353 | mDNS/Bonjour hostname access |
| TCP 1700 | QCB, legacy control |
| TCP 1702 | External Control Protocol, ASCII |
| TCP 1710 | Q-SYS Remote Control Protocol, JSON-RPC |
| TCP 80 / 443 | Web management; HTTPS for current Designer versions |
| UDP 319–320 | PTPv2 |

Sources: [Q-SYS Network Services and Protocols](<https://help.qsys.com/q-sys_8.1/Content/Networking/Protocols.htm>), [Q-SYS Multicast Traffic](<https://help.qsys.com/q-sys_9.8/Content/Networking/Multicast_Traffic.htm>).

## Fingerprints

| Protocol | Product family | Type | Identifier | Notes | Source |
| --- | --- | --- | --- | --- | --- |
| WS-Discovery | Q-SYS cameras | port | `UDP 3702` | Q-SYS cameras use WS-Discovery at 239.255.255.250. | [source](<https://help.qsys.com/q-sys_8.1/Content/Networking/Protocols.htm>) |
| QDP | Q-SYS | multicast | `224.0.23.175:2467-2470` | QDP multicast ports; unicast on port 6504. | [source](<https://help.qsys.com/q-sys_8.1/Content/Networking/Protocols.htm>) |
| QDP | Q-SYS | xml_element | `<QDP>` | Root element of QDP XML. | [source](<https://github.com/bcecilpgh/QDP-Device-Discovery/blob/997ad0de854e23680278b033f6a3c0ada64be7c6/QSC_Device_Discovery_Technical.md>) |
| QDP | Q-SYS | xml_element | `<QDP><device>` | Device announcement. | [source](<https://github.com/bcecilpgh/QDP-Device-Discovery/blob/997ad0de854e23680278b033f6a3c0ada64be7c6/QSC_Device_Discovery_Technical.md>) |
| QDP | Q-SYS | xml_element | `<QDP><control>` | Control announcement describing the active design. | [source](<https://github.com/mikejobson/qsys-discover/blob/860e045d9d9391666ae9150d1e4c98168d79dd43/README.md>) |
| QDP | Q-SYS | xml_element | `<QDP><query_ref>` | Query sent by Q-SYS Designer. | [source](<https://github.com/bcecilpgh/QDP-Device-Discovery/blob/997ad0de854e23680278b033f6a3c0ada64be7c6/QSC_Device_Discovery_Technical.md>) |
| QDP | Q-SYS | xml_field | `QDP/device/n` | Device hostname in some announcements | [source](<https://github.com/bcecilpgh/QDP-Device-Discovery/blob/997ad0de854e23680278b033f6a3c0ada64be7c6/QSC_Device_Discovery_Technical.md>) |
| QDP | Q-SYS | xml_field | `QDP/device/type` | Device type, e.g. core or lcqln | [source](<https://github.com/bcecilpgh/QDP-Device-Discovery/blob/997ad0de854e23680278b033f6a3c0ada64be7c6/QSC_Device_Discovery_Technical.md>) |
| QDP | Q-SYS | xml_field | `QDP/device/platform` | Platform, e.g. core or lcqln | [source](<https://github.com/bcecilpgh/QDP-Device-Discovery/blob/997ad0de854e23680278b033f6a3c0ada64be7c6/QSC_Device_Discovery_Technical.md>) |
| QDP | Q-SYS | xml_field | `QDP/device/part_number` | Model/part number | [source](<https://github.com/bcecilpgh/QDP-Device-Discovery/blob/997ad0de854e23680278b033f6a3c0ada64be7c6/QSC_Device_Discovery_Technical.md>) |
| QDP | Q-SYS | xml_field | `QDP/device/ref` | Device reference | [source](<https://github.com/bcecilpgh/QDP-Device-Discovery/blob/997ad0de854e23680278b033f6a3c0ada64be7c6/QSC_Device_Discovery_Technical.md>) |
| QDP | Q-SYS | xml_field | `QDP/device/is_virtual` | Whether the device is virtual | [source](<https://github.com/bcecilpgh/QDP-Device-Discovery/blob/997ad0de854e23680278b033f6a3c0ada64be7c6/QSC_Device_Discovery_Technical.md>) |
| QDP | Q-SYS | xml_field | `QDP/device/lan_a_mac` | LAN A MAC address | [source](<https://github.com/bcecilpgh/QDP-Device-Discovery/blob/997ad0de854e23680278b033f6a3c0ada64be7c6/QSC_Device_Discovery_Technical.md>) |
| QDP | Q-SYS | xml_field | `QDP/device/lan_a_ip` | LAN A IP address | [source](<https://github.com/bcecilpgh/QDP-Device-Discovery/blob/997ad0de854e23680278b033f6a3c0ada64be7c6/QSC_Device_Discovery_Technical.md>) |
| QDP | Q-SYS | xml_field | `QDP/device/lan_b_ip` | LAN B IP address | [source](<https://github.com/bcecilpgh/QDP-Device-Discovery/blob/997ad0de854e23680278b033f6a3c0ada64be7c6/QSC_Device_Discovery_Technical.md>) |
| QDP | Q-SYS | xml_field | `QDP/device/aux_a_ip` | Auxiliary A IP address | [source](<https://github.com/bcecilpgh/QDP-Device-Discovery/blob/997ad0de854e23680278b033f6a3c0ada64be7c6/QSC_Device_Discovery_Technical.md>) |
| QDP | Q-SYS | xml_field | `QDP/device/aux_b_ip` | Auxiliary B IP address | [source](<https://github.com/bcecilpgh/QDP-Device-Discovery/blob/997ad0de854e23680278b033f6a3c0ada64be7c6/QSC_Device_Discovery_Technical.md>) |
| QDP | Q-SYS | xml_field | `QDP/device/lan_a_lldp` | LLDP neighbor information | [source](<https://github.com/bcecilpgh/QDP-Device-Discovery/blob/997ad0de854e23680278b033f6a3c0ada64be7c6/QSC_Device_Discovery_Technical.md>) |
| QDP | Q-SYS | xml_field | `QDP/device/web_cfg_url` | Web configuration URL; may be absolute or relative | [source](<https://github.com/bcecilpgh/QDP-Device-Discovery/blob/997ad0de854e23680278b033f6a3c0ada64be7c6/QSC_Device_Discovery_Technical.md>) |
| QDP | Q-SYS | xml_field | `QDP/device/id_mode` | Identification mode | [source](<https://github.com/bcecilpgh/QDP-Device-Discovery/blob/997ad0de854e23680278b033f6a3c0ada64be7c6/QSC_Device_Discovery_Technical.md>) |
| QDP | Q-SYS | xml_field | `QDP/device/hw_rev` | Hardware revision | [source](<https://github.com/bcecilpgh/QDP-Device-Discovery/blob/997ad0de854e23680278b033f6a3c0ada64be7c6/QSC_Device_Discovery_Technical.md>) |
| QDP | Q-SYS | xml_field | `QDP/device/name` | Device hostname in other firmware; check both name and n | [source](<https://github.com/PeterWest110/QSysDiscoveryTool/blob/4b0b16a95d44f95d940b85838fe4f14747dcb11c/tests/test_parser.py>) |
| QDP | Q-SYS | xml_field | `QDP/device/secure_comm` | Secure communication setting | [source](<https://github.com/PeterWest110/QSysDiscoveryTool/blob/4b0b16a95d44f95d940b85838fe4f14747dcb11c/tests/test_parser.py>) |
| QDP | Q-SYS | xml_field | `QDP/device/https_server_up` | HTTPS server state | [source](<https://github.com/PeterWest110/QSysDiscoveryTool/blob/4b0b16a95d44f95d940b85838fe4f14747dcb11c/tests/test_parser.py>) |
| QDP | Q-SYS | xml_field | `QDP/device/lan_b_lldp` | LAN B LLDP neighbor information | [source](<https://github.com/PeterWest110/QSysDiscoveryTool/blob/4b0b16a95d44f95d940b85838fe4f14747dcb11c/tests/test_parser.py>) |
| QDP | Q-SYS | xml_field | `QDP/control/role` | Control role | [source](<https://github.com/PeterWest110/QSysDiscoveryTool/blob/4b0b16a95d44f95d940b85838fe4f14747dcb11c/tests/test_parser.py>) |
| QDP | Q-SYS | xml_field | `QDP/control/design_pretty` | Active design name | [source](<https://github.com/PeterWest110/QSysDiscoveryTool/blob/4b0b16a95d44f95d940b85838fe4f14747dcb11c/tests/test_parser.py>) |
| QDP | Q-SYS | xml_field | `QDP/control/design_code` | Design identifier | [source](<https://github.com/PeterWest110/QSysDiscoveryTool/blob/4b0b16a95d44f95d940b85838fe4f14747dcb11c/tests/test_parser.py>) |
| QDP | Q-SYS | xml_field | `QDP/control/primary` | Primary indicator | [source](<https://github.com/PeterWest110/QSysDiscoveryTool/blob/4b0b16a95d44f95d940b85838fe4f14747dcb11c/tests/test_parser.py>) |
| QDP | Q-SYS | xml_field | `QDP/control/redundant` | Redundancy indicator | [source](<https://github.com/PeterWest110/QSysDiscoveryTool/blob/4b0b16a95d44f95d940b85838fe4f14747dcb11c/tests/test_parser.py>) |
| QDP | Q-SYS | xml_field | `QDP/control/device_ref` | Reference linking the control record to its device | [source](<https://github.com/PeterWest110/QSysDiscoveryTool/blob/4b0b16a95d44f95d940b85838fe4f14747dcb11c/tests/test_parser.py>) |
| QDP | Q-SYS peripherals | service_match | `QDP/device/type=lcqln ; part_number=QIO-ML2x2` | Example peripheral announcement. | [source](<https://github.com/bcecilpgh/QDP-Device-Discovery/blob/997ad0de854e23680278b033f6a3c0ada64be7c6/QSC_Device_Discovery_Technical.md>) |
| QDP | Q-SYS Core | service_match | `QDP/device/type=core` | Core device announcement. | [source](<https://github.com/PeterWest110/QSysDiscoveryTool/blob/4b0b16a95d44f95d940b85838fe4f14747dcb11c/tests/test_parser.py>) |

## CMDB mapping and existing SNMP data

Map `n` or `name` to name, `part_number` to model, `lan_a_mac` to MAC, and `lan_a_ip`/`lan_b_ip` to network interfaces. Pair control and device records using `control/device_ref` = `device/ref`. Use `lan_a_lldp` to record the attached switch and port. Ignore multicast queries and non-QDP packets. QSC MAC prefixes include `00:60:74` and `58:85:6E`.

Existing SNMP notes: [AV-DISCOVERY/QSC-Q-SYS.md](../../AV-DISCOVERY/QSC-Q-SYS.md). That file notes a discrepancy between the enterprise number in the stored MIB and the IANA registration.

## Tools

- [bcecilpgh/QDP-Device-Discovery](<https://github.com/bcecilpgh/QDP-Device-Discovery/tree/997ad0de854e23680278b033f6a3c0ada64be7c6>) — MIT Q-SYS plugin and technical description of QDP.
- [PeterWest110/QSysDiscoveryTool](<https://github.com/PeterWest110/QSysDiscoveryTool/tree/4b0b16a95d44f95d940b85838fe4f14747dcb11c>) — MIT Python parser and test fixtures.
- [mikejobson/qsys-discover](<https://github.com/mikejobson/qsys-discover/tree/860e045d9d9391666ae9150d1e4c98168d79dd43>) — Go passive listener; no license file found, linked only.
- [mikejobson/QsysDiscovery](<https://github.com/mikejobson/QsysDiscovery/tree/1e13e34998baf60c7b947c2f9e553b3b85602ec8>) — C# QDP test implementation; no license file found, linked only.

```bash
tcpdump -n -s0 -A 'udp portrange 2467-2470 or udp port 6504'
```

## QRC queries added January 1, 2027

Q-SYS Remote Control (QRC) is JSON-RPC 2.0 over TCP 1710, with null-terminated messages. `StatusGet` returns engine status including Platform, State, DesignName, DesignCode, IsRedundant and IsEmulator. See [AV-CONTROL-QUERY-PROTOCOLS.md](../AV-CONTROL-QUERY-PROTOCOLS.md).
