# Panduit

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## G5 and G6 intelligent PDUs

- PEN: 19536
- sysObjectID: 1.3.6.1.4.1.19536.10.1, recorded by LibreNMS from a G5 PDU walk
- sysDescr pattern: LibreNMS recorded a G5 sysDescr containing `SN:Outlet Metered, Outlet Switched` and `PN:Device Model:`
- Model OID: 1.3.6.1.4.1.19536.10.1.1.2.1.3 (`pdug5Model`)
- Serial OID: 1.3.6.1.4.1.19536.10.1.1.2.1.8 (`pdug5SerialNumber`)
- Firmware OID: 1.3.6.1.4.1.19536.10.1.1.2.1.5 (`pdug5FirmwareVersion`)
- MAC OID: 1.3.6.1.4.1.19536.10.1.1.2.1.14 (`pdug5MACAddress`)
- Other useful OIDs: hardware version 1.3.6.1.4.1.19536.10.1.1.2.1.17 (`pdug5HWVersion`). The MIB description says 1.0 and 1.5 are G5 processors and 2.0 is a G6 processor. Outlet, input, group, and environment tables sit under 1.3.6.1.4.1.19536.10.1.
- SNMP versions: G5 application note documents SNMPv1, v2c, and v3. G6 DCIM note documents v1/v2c and v3 on port 161.
- Notes: Official G6 firmware 5.3.0 and ES2P firmware 1.13.12 ship the same `Panduit.MIB`, module `PANDUIT-MIB`, LAST-UPDATED 2025-11-05. The committed copy changes the `sysDescr` import from `RFC1213-MIB` to `SNMPv2-MIB`. After that change the module passed `smilint -l 3`, pysmi, and `snmptranslate`. G5 firmware 3.4.1 ships an older `PANDUIT-MIB` dated 2023-07-24. The previous repository copy was dated 2019-02-02.
- Source: https://www.panduit.com/en/support/download-center/power-distribution-units.html
- Source: https://www.panduit.com/content/dam/panduit/en/website/support/download-center/power-distribution-units/documents/panduit-g6-v5-3-0-gut-3-0-1-0.zip
- Source: https://github.com/librenms/librenms/pull/17188
- Source: https://www.panduit.com/content/dam/panduit/en/website/support/university-of-panduit/training-documentation/g5-ipdu-and-3rd-party-software.pdf

## EL2P PDUs using PANDUIT-PDU-MIB

- PEN: 19536
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: 1.3.6.1.4.1.19536.16.1.2.1.1.13 (`panduitPduNmcModel`)
- Serial OID: 1.3.6.1.4.1.19536.16.1.2.1.1.6 (`panduitPduSerialNum`)
- Firmware OID: 1.3.6.1.4.1.19536.16.1.2.1.1.8 (`panduitPduNmcFwVersion`)
- MAC OID: not published in the sources checked
- Other useful OIDs: NMC serial 1.3.6.1.4.1.19536.16.1.2.1.1.11. Alarm description identities added in the 2026 revision include syslog access 1.3.6.1.4.1.19536.13.2.26, datalog access .27, and device replaced .28.
- SNMP versions: not restated in the EL2P MIB header
- Notes: Official EL2P firmware 1.7.5 ships `PANDUIT-PDU-MIB` LAST-UPDATED 2026-06-11. The module passed `smilint -l 3`, pysmi, and `snmptranslate` with no edits. The previous repository copy was dated 2025-03-27.
- Source: https://www.panduit.com/content/dam/panduit/en/website/support/download-center/zip/EL2P-FW-1-7-5.zip

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
