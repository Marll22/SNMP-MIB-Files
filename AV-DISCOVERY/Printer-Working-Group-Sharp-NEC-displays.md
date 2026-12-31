# Printer Working Group / Sharp NEC displays

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## Displays implementing PWG PDM MIB

- PEN: 2699
- sysObjectID: not published in the sources checked
- sysDescr pattern: 1.3.6.1.4.1.2699.1.4.1.2.1
- Model OID: 1.3.6.1.4.1.2699.1.4.1.2.2
- Serial OID: pdmCtlrFirmwareVersion in the controller table
- Firmware OID: not published in the sources checked
- MAC OID: pdmGeneralPowerOnCount; light-source age; fan status; temperature sensors. Sharp NEC reference lists product name as NEC/model name.
- Other useful OIDs: none recorded
- SNMP versions: Sharp NEC documentation says the PDM MIB file itself is obtained from the sales company. The public SharpNECDisplaySolutions/NEC-SNMP repository publishes an NEC-annotated copy of the PWG MIB.
- Notes: https://github.com/SharpNECDisplaySolutions/NEC-SNMP
- Source: None

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
