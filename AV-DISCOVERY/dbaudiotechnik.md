# d&b audiotechnik

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited source.

## SNMP-enabled d&b devices

- PEN: 24898
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: `1.3.6.1.4.1.24898.2.1` (`fixedDeviceType`). The MIB description says it returns the device type or model, with examples DS100 and DN1.
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: device name `1.3.6.1.4.1.24898.2.2`; system time `.2.3`; IP address `.2.4`; general error `.2.5`.
- SNMP versions: not published in the sources checked
- Notes: The official zip `dbaudio-firmware-mib.zip` contains `DBAUDIO-MIB` dated 2022-08-23 and an obsolete `DBAUDIO-MIB-DS100-V1` for DS100 firmware V1. Both files use module name `DBAUDIO-MIB`, so only the current generic module was added as `D/d&b audiotechnik/DBAUDIO-MIB.mib`. The current MIB marks these objects `not-accessible` even though the descriptions say they return values. A walk is required before using them in a pattern. pysmi compiled the current module. `snmptranslate` resolved `fixedDeviceType` to `1.3.6.1.4.1.24898.2.1`. smilint warns that a revision for LAST-UPDATED is missing.
- Source: https://www.dbaudio.com/assets/products/downloads/software/firmware/dbaudio-firmware-mib.zip
- Source: https://www.dbaudio.com/global/en/products/processing-and-matrix/ds100m/
- Source: https://www.dbaudio.com/assets/products/downloads/manuals-documentation/electronics/dbaudio-datasheet-ds100m-1.4-en.pdf

## DS100M and 5D

- Notes: The DS100M datasheet lists SNMP on the LAN ports with default IP 192.168.1.100. The DS100M and 5D product pages list the same `DBAUDIO-MIB` zip dated 24.08.2022. DS100 firmware V2.00.05 release notes say the new SNMP MIB is compliant with other SNMP-enabled d&b products. Amplifiers 10D, 30D, D20, and D80 are documented for OCA/AES70 and AMX control. Those amplifier pages checked in this pass did not list the MIB zip.
- Source: https://www.dbaudio.com/global/en/products/amplifiers/5d/
- Source: https://www.dbaudio.com/assets/products/downloads/software/firmware/dbaudio-firmware-release-notes-ds100-v3.02.05-en.pdf

## ServiceNow use

Use `fixedDeviceType` only after a walk confirms the object is readable. Do not assume the not-accessible declaration matches the agent.
