# NEC / Sharp NEC

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## ViewLight and cinema projectors using 1.3.6.1.4.1.119.2.3.123

- PEN: 119
- sysObjectID: not published in the sources checked
- sysDescr pattern: 1.3.6.1.4.1.119.2.3.123.1.13.0
- Model OID: 1.3.6.1.4.1.119.2.3.123.1.12.1.0
- Serial OID: 1.3.6.1.4.1.119.2.3.123.1.2.2.0
- Firmware OID: not published in the sources checked
- MAC OID: System name .1.1.0; BIOS .1.2.1.0; host name .1.16.1.7.0. An LT380 snmpwalk posted on the Zabbix forum shows sysDescr LT380 Series and sysObjectID enterprises.848.1.5.1.1.1, while private objects are under 119.2.3.123. Lamp lifetime on that walk is .1.5.1.0.
- Other useful OIDs: SNMPv1 in the posted walk, community public.
- SNMP versions: The Zabbix thread lists VIEWLIGHT-MIB.txt as an attachment. The forum returned a Cloudflare challenge to direct download, so the MIB file was not added. Netdata metadata maps 1.3.6.1.4.1.119.2.3.123 to NEC NC Series.
- Notes: https://www.zabbix.com/forum/zabbix-help/14408-nec-projector-mib-1-3-6-1-4-1-119-2-3-123
- Source: None

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
