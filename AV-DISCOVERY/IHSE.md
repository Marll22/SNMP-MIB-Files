# IHSE

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## Draco tera matrix and 474-SNMP module

- PEN: 38034
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: 1.3.6.1.4.1.38034.1.1.3 teraType. LibreNMS example value is 48 port enterprise matrix.
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: teraManufacturer 1.3.6.1.4.1.38034.1.1.1; teraFamily .1.1.2; teraTemperature .1.4.2. The repository already contains TERACPU-MIB.
- SNMP versions: the 474-SNMP manual distinguishes an SNMPv1 module and an SNMPv3 module.
- Notes: The 474-SNMP manual states that the read-only community for the MIB file is draco.
- Source: https://www.ihse.com/wp-content/uploads/files/manuals/474-SNMP_en.pdf
- Source: repository I/IHSE/TERACPU-MIB.mib
- Source: https://mibs.librenms.org/mib/ihse-draco/TERACPU-MIB/

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
