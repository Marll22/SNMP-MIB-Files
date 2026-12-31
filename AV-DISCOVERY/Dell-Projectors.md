# Dell projectors

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

Dell enterprise 674 is shared with Dell server and client MIBs already in this repository. Projector classification needs the projector sysObjectID or the projector private tree, not PEN 674 alone.

## 5100MP

- PEN: 674
- sysObjectID: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: the published MIB listing places projector objects at 1.3.6.1.4.1.674.10899.100.1. Lamp hours are .3, temperature .5, power state .1. The same 674.10899 branch is also used by MIB-Dell-CM in OID/D/Dell/OIDS.csv, including productIDDisplayName at 674.10899.100.1. A walk is required before treating that OID as a projector lamp or state object.
- SNMP versions: not published in the sources checked
- Notes: The 5100MP reference guide prints Dell-5100MP-Projector-MIB. PDF extraction scrambled the ASN.1, so the MIB file was not added. The numeric objects from that listing are in OID/D/Dell/OIDS.csv as web-documented rows.
- Source: https://dl.dell.com/manuals/all-products/esuprt_electronics/esuprt_projector/dell-5100mp_reference%20guide_en-us.pdf

## 7700FullHD and P519HL

- PEN: 674
- sysObjectID: 7700FullHD 1.3.6.1.4.1.674.10901.200.12; P519HL 1.3.6.1.4.1.674.10901.200.18
- sysDescr pattern: Dell 7700FullHD and Dell Projector are the example sysDescr strings in those command-set documents
- Model OID: PWG pdmGeneralProductName 1.3.6.1.4.1.2699.2.4.1.2.1.0, with example values Dell 7700FullHD and Dell P519HL
- Serial OID: 1.3.6.1.4.1.2699.2.4.1.2.2.0, described as the PPID number
- Firmware OID: controller firmware is in the PWG controller table at 1.3.6.1.4.1.2699.2.4.1.3.1.1.4.1
- MAC OID: not published in the sources checked
- Other useful OIDs: display hours 1.3.6.1.4.1.2699.2.4.1.2.6.0; power state table under .4.1.1
- SNMP versions: not published as a version list in the command-set documents checked
- Notes: These later Dell projectors document the PWG projector/display MIB already indexed under Printer Working Group, plus a Dell sysObjectID.
- Source: https://dl.dell.com/manuals/all-products/esuprt_display_projector/esuprt_projector/dell-7700hd_user's%20guide2_en-us.pdf
- Source: https://downloads.dell.com/manuals/all-products/esuprt_display_projector/esuprt_projector/dell-p519hl-projector_reference-guide_en-us.pdf

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
