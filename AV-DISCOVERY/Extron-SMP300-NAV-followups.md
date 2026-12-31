# Extron SMP 300 Series SNMP defaults and NAV E 101 encoder recheck

SNMP identification notes for ServiceNow Discovery. Pull request #14 head `2cf53b37` was current before this commit. This commit does not change Extron MIB files or `OID/README.md`.

## Extron SMP 351, SMP 351 3G-SDI, SMP 352, and SMP 352 3G-SDI

- PEN: 18026.
- SMP 300 Series user guide 68-2238-01 Rev. R says the SNMP public community string default is `public`. Resetting the public community prints `SnmpP*public`. SNMP access default is Off or disable. SNMP port default is 161.
- The fetched Rev. R guide text does not print a private community default. An older SMP 351 guide revision printed private community default `private`. Do not copy that older private default onto Rev. R without the Rev. R text.
- Source: https://media.extron.com/public/download/files/userman/smp_300_series_68-2238-01_R.pdf

## Extron NAV E 501 and NAV E 101

- PEN: 18026.
- User guide 68-2751-01 Rev. D documents SIS encapsulation through NAVigator, Toolbelt, and the encoder web interface. The fetched guide text does not mention SNMP.
- Source: https://media.extron.com/public/download/files/userman/68-2751-01_D_NAV-E-501_101.pdf

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
