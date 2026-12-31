# AMX / Harman SVSI

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## SVSI N-series and related endpoints

- PEN: 41639
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: SVSI-SNMP-MIB defines svsiNAME and related encoder/decoder objects under 1.3.6.1.4.1.41639.
- SNMP versions: not published in the sources checked
- Notes: MIB and OID index are in open PR #14 and are not duplicated here.
- Source: https://www.amx.com/en-US/site_elements/net-svsi-mib-txt

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.

## NX-Series NetLinx controllers

- sysDescr pattern: SET SNMP example prints System Description `NetLinx VxWorks SNMPv1/v2c Agent`.
- Notes: The NX-Series WebConsole and Programming Guide SET SNMP example shows SNMP Enabled prompt `N`, read community `public`, and write community `private`. The master must be rebooted after the values change. This is a NetLinx controller note, not an SVSI endpoint note.
- Source: https://dextra.com.mx/img/files/PRODUCTOS/AMX/NX-3200/NX-Series.WebConsole-ProgrammingGuide.pdf
- Source: https://www.amx.com/en-US/products/nx-3200
