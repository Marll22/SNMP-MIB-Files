# RTS / Telex

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources.

## ADAM, Zeus III, Cronus, RVON, and TM-2000

- PEN: 24287, Telex Communication Inc.
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: device firmware version column `dsVersion` 1.3.6.1.4.1.24287.6.2.4.4.1.5
- MAC OID: not published in the sources checked
- Other useful OIDs: intercom name `icName8` 1.3.6.1.4.1.24287.6.2.3.4.3. Device communication `dsTalking` 1.3.6.1.4.1.24287.6.2.4.4.1.3. RVON channel up `csIsUp` 1.3.6.1.4.1.24287.6.3.2.1.1.3. TM-2000 firmware `tmVersion` 1.3.6.1.4.1.24287.6.4.1.4. The application note places intercom objects under `.6.2`, RVON under `.6.3`, and TM-2000 under `.6.4`.
- SNMP versions: not published in the sources checked
- Notes: The SNMP and AZedit application note lists MIB files Telex-REG.mib, Telex-Icom-MIB.mib, Telex-Icom-TC.mib, Telex-RVON-CAP.mib, Telex-RVON-MIB.mib, Telex-TM-CAP.mib, Telex-TM-MIB.mib, and Telex-ADAM-CAP.mib. Those files ship with AZedit. A public standalone copy was not found. Minimum firmware listed includes ZEUS-III v1.0.0, Cronus v1.3.0, ADAM MCII-e v1.3.0, TM-2000 v8.7.0, and RVON v2.0.0.
- Source: https://products.rtsintercoms.com/binary/F01U196282.PDF

## ServiceNow use

Use the application-note OIDs only after a walk confirms the instance exists. Do not invent a sysObjectID.

## ODIN

- PEN: 24287
- Notes: The ODIN manual for versions up to and including 1.1.0 documents an SNMP configuration screen. The read-only community default is `public` and the trap community default is `trap`. The manual does not print numeric OIDs. Do not assume the ADAM application-note leaf OIDs are present on ODIN until a walk confirms them.
- Source: https://www.yourside.nl/product/rts-odin-intercom-mainframe/?attachment_id=3799&download_file=xaq7xiv2kxmit
