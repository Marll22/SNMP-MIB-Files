# Elecard

SNMP identification notes for ServiceNow Discovery. Every OID below is taken from the cited source or from the MIB file.

## CodecWorks

- PEN: 50126
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not defined in the CodecWorks MIB text checked
- Serial OID: not defined in the CodecWorks MIB text checked
- Firmware OID: not defined in the CodecWorks MIB text checked
- MAC OID: not defined in the CodecWorks MIB text checked
- Other useful OIDs: `codecWorksIsActive` `1.3.6.1.4.1.50126.3.0.1`; `codecWorksUptime` `.3.0.3`; channel graph name column `1.3.6.1.4.1.50126.3.0.7.1.9`. The root assignments are in the committed `ELECARD-MIB`. The full list is in `OID/E/Elecard/OIDS.csv`.
- SNMP versions: the user guide documents SNMP notifications and does not name v1, v2c, or v3.
- Notes: `ELECARD-MIB` passed `smilint -l 3`, compiled with mibdump, and snmptranslate resolved the product nodes. `ELECARD-CODECWORKS-MIB` failed syntax checks and was indexed only. A 2026-12-31 recheck of the same public URL still failed `smilint`. The April 2026 revision text adds channel columns `codecWorksChannelInputs` `1.3.6.1.4.1.50126.3.0.7.1.13` through `codecWorksChannelStartTime` `.1.16`. The checked guide does not print a default community.
- Source: https://codecworks.elecard.online/doc/user-guide/en/_downloads/3612990e91c434507f598e61312a989b/ELECARD-MIB.txt
- Source: https://codecworks.elecard.online/doc/user-guide/en/_downloads/5971d741abba9cc93e05edcdcb475460/ELECARD-CODECWORKS-MIB.txt
- Source: https://codecworks.elecard.online/doc/user-guide/en/Guide.html

## Boro

- PEN: 50126
- Notes: The Boro guide says probes send SNMP traps and that the trap MIB is inside the account-gated probe package. No public Boro trap MIB was retrieved. The guide does not print a factory community.
- Source: https://boro.elecard.com/docs/en/UserGuide/Server/Project.Settings/Notifications/Snmp.html

## ServiceNow use

Do not classify CodecWorks from sysObjectID until a walk records that value. After enterprise 50126 is confirmed, read `codecWorksIsActive` and `codecWorksUptime`. Do not invent a serial OID.
