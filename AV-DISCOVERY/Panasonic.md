# Panasonic

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## Professional LCD/LED displays using FP-DISP MIBs

- PEN: 258
- sysObjectID: not published in the sources checked
- sysDescr pattern: 1.3.6.1.4.1.258.1000.4.2.1.1.1
- Model OID: 1.3.6.1.4.1.258.1000.4.2.1.1.3
- Serial OID: 1.3.6.1.4.1.258.1000.4.2.1.1.2 version table
- Firmware OID: 1.3.6.1.4.1.258.1000.4.2.2.2 (CAT2 macAddress)
- MAC OID: Power status 1.3.6.1.4.1.258.1000.4.2.1.3.2; temperature table under CAT1; CAT2 firmware  signage fwVersion. Product identity nodes are under 1.3.6.1.4.1.258.1000.4.1.
- Other useful OIDs: none recorded
- SNMP versions: Official display MIB zip dated 2026-01-09. Projector MIBs on PASS require a member login and were not retrieved. Multi Monitoring software traps use enterprise 1.3.6.1.4.1.258.1000.1.
- Notes: https://docs.connect.panasonic.com/prodisplays/support/rs232c_commandlist.html
- Source: None

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
