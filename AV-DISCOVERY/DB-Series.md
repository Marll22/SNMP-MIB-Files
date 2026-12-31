# DB Series

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited source.

## DB Series amplifiers

- PEN: 62211. IANA names this enterprise `DB SERIES`. This is not d&b audiotechnik, whose PEN is 24898.
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: the published MIB text lists standby `1.3.6.1.4.1.62211.1.1.1`, fan error `.1.1.2`, temperature alert `.1.1.3`, and channel status `.1.1.4` through `.1.1.7`.
- SNMP versions: not published in the sources checked
- Notes: The file at http://kcsspeakers.com/img/category/media/DBSeriesMib_v2.mib failed smilint because identifiers contain underscores and the file has syntax errors. The MIB file was not added. The numeric OIDs printed in that file were recorded as web-documented rows.
- Source: http://kcsspeakers.com/img/category/media/DBSeriesMib_v2.mib

## ServiceNow use

Treat these OIDs as unverified until a walk confirms them. Do not classify d&b audiotechnik devices with PEN 62211.
