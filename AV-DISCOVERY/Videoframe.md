# Videoframe Systems

SNMP identification notes for ServiceNow Discovery. Every OID below is taken from the committed MIBs.

## Signal monitoring frames

- PEN: 4596
- sysObjectID: `VIDEOFRAME-GENERIC-MIB` says `sysObjectID` is taken from the `vfRegistrations` branch. A single numeric sysObjectID for every product was not published.
- sysDescr pattern: not published in the sources checked
- Model OID: box part number column `vfBoxPartNo` `1.3.6.1.4.1.4596.3.1.3.1.3`
- Serial OID: not published as a dedicated serial object. Box name column is `vfBoxId` `1.3.6.1.4.1.4596.3.1.3.1.2`.
- Firmware OID: `vfBoxSoftwareRev` `1.3.6.1.4.1.4596.3.1.3.1.8`
- MAC OID: not published in the sources checked
- Other useful OIDs: power supply A `vfBoxPsAStatus` `.1.3.1.3.1.4`, power supply B `.1.3.1.3.1.5`, failover `.1.3.1.3.1.6`, box state `.1.3.1.3.1.9`. Signal monitoring modules are in `VIDEOFRAME-SIGMON-MIB` and the VM0001, VM0002, VM0006, VM0007, and VM0010 modules.
- SNMP versions: not stated in the MIB headers checked
- Notes: Eight Videoframe modules are already stored under `V/Videoframe Systems/`. The generic MIB grants a non-exclusive license to use the specification for management of Videoframe products.
- Source: V/Videoframe Systems/VIDEOFRAME-GENERIC-MIB.mib
- Source: V/Videoframe Systems/VIDEOFRAME-REGISTRATIONS-MIB.mib

## ServiceNow use

Classify from PEN 4596. Use `vfBoxPartNo` and `vfBoxSoftwareRev` after a walk confirms the box table is populated.

## VF0037 GPI VNODE

- Notes: iControl lists VF0037 GPI VNODE with plug-in `GPI VNODE`. The registrations MIB describes `1.3.6.1.4.1.4596.6.2.3` as the VF100 GPI SNMP Agent. Do not assume a VF0037 returns that value. See `MTM400-Route6000-VF0037-Sencore-followups.md`.
