# AG Neovo

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## NSD, PD, and QX signage displays

- PEN: not found in the IANA file checked
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: none recorded. The NSD command list and PD command manual document model name, power, input, brightness, and related status over RS-232 and LAN.
- SNMP versions: not published in the sources checked
- Notes: LAN control uses TCP port 5000. SNMP was not listed in the command documents checked. No public AG Neovo MIB was found.
- Source: https://www.agneovo.com/wp-content/uploads/2024/07/NSD-3203-4303-5503-6503_AGN_Command-List_V6.0_20250320.pdf
- Source: https://www.agneovo.com/global/software/neovo-controller

## ServiceNow use

These displays are not SNMP Discovery targets based on the sources checked. Use the LAN command protocol only if the CMDB process already supports it.
