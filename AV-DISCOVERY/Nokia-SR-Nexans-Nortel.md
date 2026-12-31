# Nokia SR OS, Nexans, and Nortel chassis

SNMP identification notes for ServiceNow Discovery. Modules named here are already stored. Pull request #14 changes the Alcatel OID index, so this branch does not change that index.

## Nokia SR OS

- PEN: 6527, Nokia, formerly Alcatel-Lucent.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.6527`. The global MIB says product registration OIDs under `timetraServiceRouters` are used as sysObjectID. Example: 7750 SR-1 `1.3.6.1.4.1.6527.1.3.1`.
- Serial OID: hardware serial column `tmnxHwSerialNumber` `1.3.6.1.4.1.6527.3.1.2.2.1.8.1.5`.
- Firmware OID: `sgiSwMajorVersion` `1.3.6.1.4.1.6527.3.1.2.1.1.5`, `sgiSwMinorVersion` `1.3.6.1.4.1.6527.3.1.2.1.1.6`, and `sgiSwVersionModifier` `1.3.6.1.4.1.6527.3.1.2.1.1.7`. LibreNMS reads instance `.0`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/timos.yaml
- Source: A/Alcatel/TIMETRA-SYSTEM-MIB.mib and A/Alcatel/TIMETRA-CHASSIS-MIB.mib

## Nexans

- PEN: 266. IANA lists Aginode Germany GmbH. The stored Nexans MIB uses that enterprise number.
- Model OID: `infoProductNo` `1.3.6.1.4.1.266.20.1.3`. Description `infoDescr` `1.3.6.1.4.1.266.20.1.1`.
- Serial OID: `infoSeriesNo` `1.3.6.1.4.1.266.20.1.5`. SFP serial column `sfpInfoSerialNumber` `1.3.6.1.4.1.266.20.5.1.1.6`.
- Firmware OID: `infoMgmtFirmwareVersion` `1.3.6.1.4.1.266.20.1.9`.
- Source: OID/N/Nexans/OIDS.csv

## Nortel and SynOptics

- PEN: 45. IANA lists SynOptics. The stored Nortel index uses that enterprise number for chassis objects.
- Model OID: `s5ChasDescr` `1.3.6.1.4.1.45.1.6.3.1.2`.
- Serial OID: `s5ChasSerNum` `1.3.6.1.4.1.45.1.6.3.1.6`.
- Firmware OID: `s5ChasVer` `1.3.6.1.4.1.45.1.6.3.1.5`.
- Notes: Ciena SAOS also uses former Nortel PEN 562 and is documented separately.
- Source: OID/N/Nortel/OIDS.csv

## ServiceNow use

Classify Nokia SR OS on PEN 6527 and read the hardware serial column and the three software version objects. Classify Nexans switches on PEN 266 and read `infoSeriesNo`. Classify SynOptics and Nortel chassis on PEN 45 and read `s5ChasSerNum`.
