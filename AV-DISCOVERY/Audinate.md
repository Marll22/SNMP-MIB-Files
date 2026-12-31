# Audinate

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## Dante Domain Manager and Audinate MIB objects

- PEN: 31682
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: danteDomainMgrVersion 1.3.6.1.4.1.31682.3.2.3.1.1
- MAC OID: not published in the sources checked
- Other useful OIDs: Repository MIBs AUDINATE-MIB and DANTEDOMAIN-MIB define the dante node at 1.3.6.1.4.1.31682.3. No public monitoring template for these MIBs was found in this pass.
- SNMP versions: not published in the sources checked
- Notes: Use the MIB objects already in A/Audinate. This pass did not find a public sysObjectID-to-model table. Audinate support says the public MIBs monitor DDM version, license, service status, and domain health. The stored Dante Domain Manager MIB does not define a device serial object.
- Source: Repository A/Audinate MIBs
- Source: https://support.getdante.com/hc/en-gb/articles/5508261991327-MIBs-for-SNMP-Integration

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.

## Dante Domain Manager community field

- PEN: 31682
- Notes: DDM User Guide 1.9 says SNMP enable makes DDM a read-only SNMPv2c agent. The Community Password is entered by the operator. The fetched guide does not print a factory community named `public`.
- Source: https://dev.audinate.com/GA/ddm/userguide/pdf/latest/AUD-MAN-DDM-User_Guide-v1.9.pdf
