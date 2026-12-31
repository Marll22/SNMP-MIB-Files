# Vizrt

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited source.

## Viz Engine

- PEN: 27566
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: 1.3.6.1.4.1.27566.1.1.1.N.8
- MAC OID: not published in the sources checked
- Other useful OIDs: System ID / dongle 1.3.6.1.4.1.27566.1.1.1.N.9; on-air .2; genlock .12. N is the engine channel.
- SNMP versions: SNMPv2c
- Notes: Vizrt says the Windows SNMP extension supports v2c. No standalone MIB file was found; the OID table is published in the Viz Engine guide.
- Source: https://docs.vizrt.com/viz-engine-guide/5.2/SNMP_Viz_Engine_OIDs.html

## Viz Graphic Hub

- PEN: 27566
- Notes: The Viz Engine SNMP support page assigns Graphic Hub product branch 2 under `1.3.6.1.4.1.27566`. The agent is `VizGraphicHubSnmpExt.dll` and supports SNMPv2c. No Graphic Hub OID table was published. Graphic Hub 3.9.3 release notes say the SNMP component was removed from the bundle installers as deprecated. Pull request #14 already updates the Vizrt OID index, so that file was not changed here.
- Source: https://docs.vizrt.com/viz-engine-guide/5.4/SNMP_Support.html
- Source: https://documentation.vizrt.com/graphic-hub-rn/3.9/Graphic_Hub_Release_Notes.html

## Viz Trio and Viz Pilot

- PEN: 27566
- Notes: The Viz Engine SNMP support page names SNMP extension DLLs for Viz Engine and Viz Graphic Hub only. The checked page does not name a Trio or Pilot SNMP agent.
- Source: https://docs.vizrt.com/viz-engine-guide/5.4/SNMP_Support.html
