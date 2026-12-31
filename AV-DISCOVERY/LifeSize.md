# LifeSize

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## Room, Team, Express, and Passport systems

- PEN: 20341
- sysObjectID: a SolarWinds user reported 1.3.6.1.4.1.20341.2.3 for Team 220, Team MP, Express 220, Express, and Passport. That value is a user report, not a vendor MIB statement.
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: an oidview listing of LIFESIZE-PREFERENCES-MIB placed preference objects under 1.3.6.1.4.1.20341.4.3, including autoAnswer at .4.3.1.6. The MIB file itself was not retrieved. oidview returned HTTP 403 to direct download, and GitHub code search found no LifeSize MIB file.
- SNMP versions: administrator guides say the systems support SNMPv3 and that SNMP is enabled by default
- Notes: Guides say LifeSize MIBs were available as ASCII text files from lifesize.com/support. That download was not recovered in this pass. SNMP can be disabled under Administrator Preferences, Security, General.
- Source: https://www.dekom.com/fileadmin/pdf/LifeSize_Team220_AdminGuide_v4.5_en.pdf
- Source: https://thwack.solarwinds.com/discussion/75825/hello-can-you-provide-a-feature-request-for-the-following-lifesize-models-please
- Source: https://www.oidview.com/mibs/20341/LIFESIZE-PREFERENCES-MIB.html

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
