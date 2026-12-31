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

## 4220, 4320, S320, S520, 7700FullHD, S510, S560, and P519HL

- PEN: 674
- sysObjectID: 4220 and 4320 `1.3.6.1.4.1.674.10901.200.10`; 7700FullHD `.200.12`; S320 `.200.15`; S520 `.200.17`; P519HL, S510, and S560/S560P/S560T `.200.18`
- sysDescr pattern: Dell 4220, Dell S320, Dell S520, Dell 7700FullHD, Dell Projector, and Dell projector are the example sysDescr strings in those command-set documents
- Model OID: PWG pdmGeneralProductName 1.3.6.1.4.1.2699.2.4.1.2.1.0, with example values that include Dell 4220, Dell S320, Dell S520, Dell 7700FullHD, Dell P519HL, and Dell S560 / S560P / S560T
- Serial OID: 1.3.6.1.4.1.2699.2.4.1.2.2.0, described as the PPID number
- Firmware OID: controller firmware is in the PWG controller table at 1.3.6.1.4.1.2699.2.4.1.3.1.1.4.1
- MAC OID: not published in the sources checked
- Other useful OIDs: display hours 1.3.6.1.4.1.2699.2.4.1.2.6.0; power state table under .4.1.1
- SNMP versions: not published as a version list in the command-set documents checked
- Notes: These later Dell projectors document the PWG projector/display MIB already indexed under Printer Working Group, plus a Dell sysObjectID. S560 shares sysObjectID `.200.18` with P519HL and S510, so model classification needs pdmGeneralProductName.
- Source: https://dl.dell.com/manuals/all-products/esuprt_display_projector/esuprt_projector/dell-4220_reference%20guide2_en-us.pdf
- Source: https://dl.dell.com/manuals/all-products/esuprt_electronics/esuprt_projector/dell-s320_reference%20guide2_en-us.pdf
- Source: https://www.manualsdir.com/manuals/618395/dell-s520-projector.html
- Source: https://dl.dell.com/manuals/all-products/esuprt_display_projector/esuprt_projector/dell-7700hd_user's%20guide2_en-us.pdf
- Source: https://downloads.dell.com/manuals/all-products/esuprt_display_projector/esuprt_projector/dell-p519hl-projector_reference-guide_en-us.pdf
- Source: https://dl.dell.com/manuals/all-products/esuprt_display_projector/esuprt_projector/dell-s560-projector_White%20Papers1_en-us.pdf
- Source: https://www.manualsdir.com/manuals/620089/dell-s510-interactive-projector.html

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.

## 4320 sysObjectID

- PEN: 674
- sysObjectID: the Dell 4320 SNMP command-set document lists `1.3.6.1.4.1.674.10901.200.11`
- sysDescr pattern: `Dell 4320`
- Notes: The earlier 4220/4320 row cites sysObjectID `.200.10` from the 4220 command set. Use the 4320 table value for a 4320 and confirm with pdmGeneralProductName. The 4220/4320 user guide does not print a factory community name.
- Source: https://downloads.dell.com/manuals/all-products/esuprt_display_projector/esuprt_projector/dell-4320_reference%20guide2_en-us.pdf
