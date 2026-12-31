# NEC / Sharp NEC

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## ViewLight and cinema projectors using 1.3.6.1.4.1.119.2.3.123

- PEN: 119
- sysObjectID: not published in the sources checked. An LT380 snmpwalk posted on the Zabbix forum shows sysObjectID enterprises.848.1.5.1.1.1, while private objects are under 119.2.3.123.
- sysDescr pattern: the same LT380 walk shows sysDescr LT380 Series
- Model OID: 1.3.6.1.4.1.119.2.3.123.1.13.0 productName/vModelName
- Serial OID: 1.3.6.1.4.1.119.2.3.123.1.12.1.0, with an alternate serial at .1.14.0
- Firmware OID: 1.3.6.1.4.1.119.2.3.123.1.2.2.0 vVerFirm. BIOS is .1.2.1.0 and projector version is .1.12.5.0.
- MAC OID: not published in the sources checked
- Other useful OIDs: system name .1.1.0; host name .1.16.1.7.0; LT380 lamp lifetime .1.5.1.0; filter usage .1.5.2.0; power status .2.1.0.
- SNMP versions: SNMPv1 in the posted LT380 walk
- Notes: The posted walk uses community public. That is an example from the forum, not a stated factory default. The Zabbix thread lists VIEWLIGHT-MIB.txt as an attachment. The forum returned a Cloudflare challenge to direct download, so the MIB file was not added. Netdata metadata maps 1.3.6.1.4.1.119.2.3.123 to NEC NC Series. ShowTrak's projector profile says NEC publishes no corroborated lamp-hour OID for general monitoring and recommends PJLink for office and installation lines.
- Source: https://github.com/jamiegau/cinema-nmap-scripts/blob/main/cinema-nec-projector.nse
- Source: https://www.zabbix.com/forum/zabbix-help/14408-nec-projector-mib-1-3-6-1-4-1-119-2-3-123
- Source: https://github.com/ShowTrak/ShowTrakServer/blob/master/src/Modules/MonitoringMethods/_snmp-projector-profiles.ts

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.

## SNMP enabled by default advisory

- PEN: 119
- Notes: JVN advisory JVNVU#91077448 says multiple Sharp NEC Display Solutions projectors have SNMP enabled by default and can be accessed with community name `public`. SNMP enable or disable cannot be changed on the management page. The Sharp Japan advisory lists JL models. NP-PA803U is not in the NVD model list checked for CVE-2024-7011.
- Source: https://jvn.jp/en/vu/JVNVU91077448/index.html
- Source: https://sharp-displays.jp.sharp/jp/support/info/Projector_vulnerability_202408.html
