# Peak Audio CobraNet

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources.

## CobraNet devices

- PEN: 2680
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: `1.3.6.1.4.1.2680.1.1.1.6` (`firmwareMfgProductId`), used together with `firmwareMfgId` `1.3.6.1.4.1.2680.1.1.1.5`
- Serial OID: not published in the sources checked
- Firmware OID: `1.3.6.1.4.1.2680.1.1.1.2` (`firmwareMajorVersion`), with minor and boot versions beside it
- MAC OID: not published as a scalar in the sources checked
- Other useful OIDs: `firmwareHardwarePlatform` `1.3.6.1.4.1.2680.1.1.1.9` and `firmwareHardwareVersion` `.1.1.1.10`. Full index is `OID/P/Peak Audio/OIDS.csv`.
- SNMP versions: SNMPv1, according to the RAVE SNMP note
- Notes: Cirrus Logic publishes `cobranet.mib`, module `PEAKAUDIO-MIB`, at https://www.cirrus.com/pubs/software/cobranet.mib. The RAVE "Getting Started with SNMP" note says CobraNet supports SNMP port 161 only, read community `public`, and write community `private`, for RAVE products with CobraNet 2.6.9 or later. That community statement is from the RAVE note, not from the MIB file. `smidump` reports errors because `PhysAddress` is imported from RFC1213-MIB and some index objects have no range. The numeric OIDs were still resolved by the repository extractor.
- Sources: https://www.cirrus.com/pubs/software/cobranet.mib and the RAVE SNMP note mirrored at device.report

## ServiceNow use

Use `firmwareMfgId` and `firmwareMfgProductId` to distinguish CobraNet OEMs after the device is known to answer on the Peak Audio tree. Confirm the instance with a walk. Do not expect traps from the RAVE implementation described in that note.
