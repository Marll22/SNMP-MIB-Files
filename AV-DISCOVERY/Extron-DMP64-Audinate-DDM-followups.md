# Extron DMP 64 Plus SNMP defaults and Dante Domain Manager community field

SNMP identification notes for ServiceNow Discovery. Pull request #14 head `2cf53b37` was current before this commit. This commit does not change Extron MIB files, Audinate MIB files, QSC MIB files, or `OID/README.md`.

## Extron DMP 64 Plus

- PEN: 18026.
- User guide 68-3291-01 Rev. G says SNMP Access default is Disabled. Resetting the read-only community prints `SnmpP * public`.
- Source: https://media.extron.com/public/download/files/userman/dmp_64_plus_68-3291-01_G.pdf

## Dante Domain Manager community field

- PEN: 31682.
- DDM User Guide 1.9 says that when SNMP is enabled, DDM becomes a read-only SNMPv2c agent. The Community Password is entered by the operator. The fetched guide does not print a factory community named `public`.
- Source: https://dev.audinate.com/GA/ddm/userguide/pdf/latest/AUD-MAN-DDM-User_Guide-v1.9.pdf

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
