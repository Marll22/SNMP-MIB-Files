# Ricoh projectors

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## PJ X5460 / PJ WX5460 / PJ HD5450

- PEN: 367 is registered to RICOH Co. Ltd. That PEN is already used by Ricoh printer MIBs in this repository. No projector-specific sysObjectID was published in the sources checked.
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: the user manual says the Network menu displays the MAC address. It does not publish an SNMP MAC OID.
- Other useful OIDs: not published in the sources checked
- SNMP versions: not published in the sources checked
- Notes: The RICOH PJ user manual documents network settings and PJLink password control. It does not document SNMP. Newer PJ Monitoring & Setting Software manages projectors and does not describe an SNMP MIB. Printer RicohPrivateMIB objects must not be used to classify a projector. Search hits for PJ Network Manager manuals describe the Sanyo/Eiki SNMP manager already indexed under Sanyo, and those manuals were not treated as Ricoh projector documentation.
- Source: http://support.ricoh.com/bb_v1oi/pub_e/oi/0001057/0001057826/VY0426221A/Y0426221A_en.pdf
- Source: https://www.ricoh.co.jp/support/products/ricoh-projector/monitoring-setting-software

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
