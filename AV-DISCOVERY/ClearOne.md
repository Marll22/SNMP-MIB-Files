# ClearOne

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources.

## CONVERGE Pro and SR1212

- PEN: 21831
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: manuals say the Installation and Documentation CD contains SNMP MIB files for each device type. The public ConvergePro BetaCD mirror at pdf.textfiles.com did not contain `.mib` files. The nested G-Ware, RAV-Ware, and tabletop software zips also had no MIB filenames. The former clearone.com all-documents zip URL now returns the ClearOne closure page and HTTP 404 for the zip. A recheck of `https://www.clearone.com/all-documents-zip-file` on 2026-12-31 again returned HTTP 404.
- SNMP versions: SNMPv2C, according to the CONVERGE Pro SNMP test guide summary
- Notes: The serial command guide says the default SNMP read community is `public` and the default write community is `private`. A Control Master unit handles SNMP for the site. Slave units report events to the Control Master. Traps mentioned in the test-guide summary include reboot, call active/inactive, safety mute, DSP errors, and firmware upload.
- Sources: CONVERGE Pro manuals; https://www.manuallib.com/file/clearone-880-application-note/ ; ClearOne serial command excerpts for SNMPREADCOMM and SNMPWRITECOMM

## ServiceNow use

PEN 21831 is enough to recognize the vendor only after a walk returns that enterprise. Do not invent CONVERGE OIDs until a MIB file is obtained.

## CONVERGE Pro 2

- PEN: 21831
- Notes: Serial commands reference DOC-0293-001 lists STACK SNMP_MGR READ_PASSWORD and WRITE_PASSWORD with Default N/A. Do not copy CONVERGE Pro `public` and `private` defaults onto CONVERGE Pro 2 without a printed Pro 2 source.
- Source: https://api.meleven.de/out/sea/ec.eb.db.CONVERGEPro2SerialCommandsReferenceen.PDF
