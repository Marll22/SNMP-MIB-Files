# Barco

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## ClickShare Base Unit

- PEN: 7312
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: 1.3.6.1.4.1.7312.2468.1.1.4 (article code)
- Serial OID: 1.3.6.1.4.1.7312.2468.1.1.5
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: Room name 1.3.6.1.4.1.7312.2468.1.1.1; uptime .1.1.6; total uptime .1.1.7; temperature .1.2.3; high-temperature threshold .1.2.4. sysName is hardcoded as BaseUnit.
- SNMP versions: SNMPv3
- Notes: Barco documents default SNMPv3 username Integrator and password Integrator. SNMP is enabled by default in all security levels on the listed ClickShare models. Official MIB zip R3306289 is published, SHA256 4dbb6a8fb785834413e8c255e5c776d735f6b8c7a3a896931b7c58f4bc2d3966. Direct download from this environment returned HTTP 403; the repository already contains BARCO-CLICKSHARE-MIB.
- Source: https://www.barco.com/en/support/knowledge-base/3690-clickshare-base-snmp-v-3

## Digital cinema projector

- PEN: 12612
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: 1.3.6.1.4.1.12612.220.11.2.2.1.0
- Serial OID: 1.3.6.1.4.1.12612.220.11.2.2.8.0 barcoPackageVersion
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: TI package 1.3.6.1.4.1.12612.220.11.1.2.12.0; lamp serial .2.2.4.1.0.
- SNMP versions: not published in the sources checked
- Notes: OIDs from the public cinema-nmap-scripts Barco projector script. No public BARCO-ME-DCP-MIB file was added.
- Source: https://github.com/jamiegau/cinema-nmap-scripts/blob/main/cinema-barco-projector.nse

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
