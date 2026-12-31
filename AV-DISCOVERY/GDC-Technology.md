# GDC Technology

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## SR and SX cinema servers and IMBs

- PEN: 28713
- sysObjectID: not published in the sources checked
- sysDescr pattern: the cinema-nmap example output includes description GDC D-cinema server. That string is an example in the script output, not a published sysDescr rule.
- Model OID: 1.3.6.1.4.1.28713.1.1.1.0 model
- Serial OID: 1.3.6.1.4.1.28713.1.1.2.0 serialNumber
- Firmware OID: 1.3.6.1.4.1.28713.1.1.4.0 softwareVersion. OS version is .1.1.3.0.
- MAC OID: not published in the sources checked
- Other useful OIDs: manufacturer .1.1.7.0; auditorium number .1.1.9.0; motherboard and BIOS fields under .1.2. Location uses sysLocation 1.3.6.1.2.1.1.6.0.
- SNMP versions: not published in the sources checked
- Notes: The SR-1000 manual says SNMP is an option, is disabled in the illustrated configuration, and sends traps for ingest, dropped frames, invalid KDM, storage, CPU temperature, battery, and Ethernet link. The MIB is described by third-party monitoring notes as available through the GDC support portal. No public GDC-DC-MIB file was found.
- Source: https://github.com/jamiegau/cinema-nmap-scripts/blob/main/cinema-gdc-player.nse
- Source: https://www.gdc-tech.com/wp-content/uploads/2022/03/GDC_SR-1000-User-Manual_20220107.pdf

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
