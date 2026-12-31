# Ecreso

SNMP identification notes for ServiceNow Discovery. Every OID below is taken from the repository MIB index or the cited LibreNMS definition.

## Ecreso FM transmitters

Audemat HQSound and Goldeneagle AM notes, including HQSound serial OID `1.3.6.1.4.1.5299.16.1.1.6.0`, are in `TT1260-Foxcom-Cavena-HQSound-followups.md`.

- PEN: 6404, ECRESO. WorldCast Systems also holds PEN 5299.
- sysObjectID: LibreNMS detection matches the generic net-snmp value `.1.3.6.1.4.1.8072.3.2.10` and then reads `syGeType`.
- sysDescr pattern: not published in the sources checked
- Model OID: `syGeType` `1.3.6.1.4.1.6404.3.1.2.9.1.1`. LibreNMS accepts values matching `E01`, `E03`, `G20`, or `G10`. Discovery maps those strings to 100 W, 300 W, 1000 W, and 2000 W.
- Serial OID: `syGeSerial` `1.3.6.1.4.1.6404.3.1.2.9.1.8`
- Firmware OID: `syGeSoftRel` `1.3.6.1.4.1.6404.3.1.2.9.1.6`
- MAC OID: not published in the sources checked
- Other useful OIDs: location `syGeLocation` `1.3.6.1.4.1.6404.3.1.2.9.1.11`. LibreNMS discovery also polls forward power, reflected power, VSWR, frequency, and ambient, internal, exciter, and PSU temperatures.
- SNMP versions: not separately named in the LibreNMS definition checked
- Notes: The repository already stores `W/Worldcast Systems/ECRESO-FM-TRANS-MIB.mib` and indexes it in `OID/W/Worldcast Systems/OIDS.csv`. The MIB header says Copyright WorldCast Systems, all rights reserved. The existing file was left unchanged.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/ecresofm-os.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/ecresofm-os.yaml
- Source: https://github.com/librenms/librenms/blob/master/mibs/worldcastsystems/ECRESO-FM-TRANS-MIB

## ServiceNow use

Do not classify Ecreso transmitters from the generic net-snmp `sysObjectID` alone. After that value is seen, read `syGeType` and accept the E01, E03, G10, and G20 strings recorded by LibreNMS. Use `syGeSerial` and `syGeSoftRel` for serial and firmware.
