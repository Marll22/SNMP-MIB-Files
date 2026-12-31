# EVS Broadcast Equipment

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## XT and related video servers

- PEN: 5353
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: a public Zabbix template records operational status `1.3.6.1.4.1.5353.2.2.1.1.1.6.1`, PSU status `1.3.6.1.4.1.5353.3.2.1.1.2.0`, recorder channel count `.3.2.1.3.1.0`, total capacity `.3.2.1.4.1.0`, and free space `.3.2.1.4.2.0`. The full list is in `OID/E/EVS Broadcast Equipment/OIDS.csv`.
- SNMP versions: XNet Monitor manuals say monitoring uses SNMP. They do not name v1, v2c, or v3.
- Notes: The manuals say the MIB is defined on each EVS server. The EVS download area requires a customer login. No public MIB file was retrieved. XNet Monitor polls the PC LAN connector, not the high-bandwidth video Ethernet ports. The XT-VIA technical reference lists SNMP on UDP port 161 and traps on UDP port 162, and says the default or public community is read-only. The public Zabbix template does not print a serial OID.
- Source: https://manualzz.com/doc/6802939/evs-xnet-web-monitor-snmp-monitoring-user-manual
- Source: https://www.hibino-provision.co.jp/support/evs/files/XNetMonitor_userman_1.6.11_JP.pdf
- Source: https://www.hibino-provision.co.jp/support/evs/files/xtvia_TechRef_20.5_JP.pdf
- Source: OID/E/EVS Broadcast Equipment/OIDS.csv

## Cerebrum

- PEN: 5353
- Notes: The Cerebrum V2.9 product sheet lists license `CRBM-SNMP-Supp` to monitor and control SNMP devices. The checked sheet does not say that the Cerebrum server itself answers SNMP, and it does not print a Cerebrum sysObjectID.
- Source: https://evs.com/sites/default/files/2026-08/Cerebrum%20-%20product%20Sheet%20%2B%20protocol%20list%20V2.9.pdf

## ServiceNow use

Classify EVS servers only after a walk shows the 5353 tree. Use the template status OIDs for monitoring. Do not invent a sysObjectID that the sources did not print. Do not classify a Cerebrum server from the XT-VIA SNMP notes.
