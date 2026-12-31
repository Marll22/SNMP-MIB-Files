# Guntermann & Drunck

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## KVM matrix, extender, and ControlCenter products

- PEN: 32828
- sysObjectID: product nodes are registered under 1.3.6.1.4.1.32828.3 in GUD-SMI-MIB, including matrix, extender, and ControlCenter families. A live sysObjectID value was not published in the sources checked.
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: the repository already contains GUD-SMI-MIB, GUD-GENERALTRAP-MIB, GUD-CCDC-MIB and related modules. Those objects are now indexed in OID/G/Gdsys/OIDS.csv.
- SNMP versions: not published in the sources checked
- Notes: Observium publishes the same GUD MIB set. No additional public MIB file beyond the repository set was added in this pass.
- Source: repository G/Gdsys MIBs
- Source: https://mibs.observium.org/mib/GUD-SMI-MIB/

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
