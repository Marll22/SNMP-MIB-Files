# Tandberg Television and Ericsson Television

SNMP identification notes for ServiceNow Discovery. Every OID below is taken from the cited source or from a committed MIB.

## RX8000 and RX8200 receivers

- PEN: 1773, Tandberg Television. Ericsson Television later used the same enterprise.
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: `cfgProductName` `1.3.6.1.4.1.1773.1.1.1.7`. The MIB description gives examples TT7140, MX8400, and EN5990.
- Serial OID: board serial column `cfgBoardSerialNumber` `1.3.6.1.4.1.1773.1.1.3.1.8`
- Firmware OID: board software column `cfgSoftwareVersion` `1.3.6.1.4.1.1773.1.1.3.1.4`. Hardware column `cfgHardwareVersion` `1.3.6.1.4.1.1773.1.1.3.1.5`.
- MAC OID: not published in the sources checked
- Other useful OIDs: `ETV-Base-MIB` places `general` at `1.3.6.1.4.1.1773.1.1`, `content` at `.1.2`, and `modules` at `.1.3`. `ETV-AlarmTrap-MIB` defines alarm traps under `general`.
- SNMP versions: not restated in the MIB files. A THWACK note says the RX8200 MIB downloads from the device. MediaKind Controller documentation describes SNMP v2c and v3 trap destinations.
- Notes: LibreNMS issue 9304 attached `librenms_ericrsson_rx8200_mib.zip`. Four modules from that zip passed `smilint -l 3` and compiled with pysmi: `ETV-Base-MIB`, `ETV-Types-TC`, `ETV-AlarmTrap-MIB`, and `ETV-Configuration-MIB`. Those files are stored under `T/Tandberg Television/`. The RX8000 product modules in the same zip failed `smilint`, including underscore identifiers and missing `MODULE-IDENTITY` clauses, and were not committed. The MIB disclaimer says the files are provided free of charge to third parties building a monitoring solution.
- Source: https://github.com/librenms/librenms/issues/9304
- Source: https://github.com/librenms/librenms/files/2453675/librenms_ericrsson_rx8200_mib.zip
- Source: T/Tandberg Television/ETV-CONFIGURATION-MIB.mib
- Source: https://thwack.solarwinds.com/discussion/94351/broadcast-media-controller-monitoring-a-leg-up

## ServiceNow use

Classify from PEN 1773 together with `cfgProductName`. Read serial and software version from the board table after a walk confirms the row indexes on the target firmware.
