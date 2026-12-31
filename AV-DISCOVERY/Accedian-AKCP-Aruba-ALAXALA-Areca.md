# Accedian, AKCP, Aruba wireless, ALAXALA, and Areca

SNMP identification notes for ServiceNow Discovery. Modules named here are already stored. Pull request #14 adds Areca subsystem MIB files and `OID/A/Areca/OIDS.csv`, so this branch does not change those files.

## Accedian

- PEN: 22420. IANA lists 22420 as accedian, Inc.
- sysDescr pattern: LibreNMS matches sysDescr starting `AMN-`, `AEN-`, or `AMO-`.
- Model OID: `acdDescCommercialName` `1.3.6.1.4.1.22420.1.1.1`. LibreNMS reads instance `.0`.
- Serial OID: `acdDescSerialNumber` `1.3.6.1.4.1.22420.1.1.6`. LibreNMS reads instance `.0`.
- Firmware OID: `acdDescFirmwareVersion` `1.3.6.1.4.1.22420.1.1.4`. LibreNMS reads instance `.0`.
- Notes: Accedian modules and `OID/A/Accedian Networks/OIDS.csv` are already stored. `snmptranslate` resolved the three instances.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/aen.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/aen.yaml

## AKCP sensorProbe

- PEN used by LibreNMS and stored modules: 3854. The IANA enterprise-numbers file checked in this pass lists 3854 as KCP, Inc.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.3854`.
- sysDescr pattern: LibreNMS discovery regex `/(?<hardware>SP\d+)/`.
- Model OID: LibreNMS hardware template combines `hhmsAgentManufName` `1.3.6.1.4.1.3854.1.1.6` and `hhmsAgentHtmlView` `1.3.6.1.4.1.3854.1.1.8`. `snmptranslate` resolved `hhmsAgentManufName.0`.
- Serial OID: the stored AKCP OID index does not define a chassis serial object.
- Notes: AKCP modules and `OID/A/AKCP/OIDS.csv` are already stored. These probes are used for rack temperature monitoring.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/akcp.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/akcp.yaml

## ArubaOS controllers

- PEN: 14823, Aruba, a Hewlett Packard Enterprise company.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.14823.` and Alcatel AOS-W prefix `1.3.6.1.4.1.6486.800.1.1.2.2.2.`. It excludes Instant AP products `1.3.6.1.4.1.14823.1.2` and ClearPass `1.3.6.1.4.1.14823.1.6`. A second rule matches sysDescr `ArubaOS` with the same exclusions.
- sysDescr pattern: LibreNMS discovery regex `/(\(MODEL: (?<hardware>.+)\),)? Version (?<version>\S+)/`.
- Model OID: `wlsxSysExtModelName` `1.3.6.1.4.1.14823.2.2.1.2.1.3`. `snmptranslate` resolved instance `.0`. LibreNMS discovery itself uses the sysDescr model capture.
- Serial OID: LibreNMS ArubaOS discovery does not define a chassis serial. Stored objects include license serial `wlsxSysExtLicenseSerialNumber` `1.3.6.1.4.1.14823.2.2.1.2.1.11` and card serial column `sysExtCardSerialNo` `1.3.6.1.4.1.14823.2.2.1.2.1.16.1.6`. Those are not chassis serials.
- MAC OID: `wlsxSysExtSwitchBaseMacaddress` `1.3.6.1.4.1.14823.2.2.1.2.1.7`.
- Notes: Aruba modules and `OID/A/Aruba/OIDS.csv` are already stored. HP ProCurve and Aruba switch notes are in `Cisco-IOS-HP-ProCurve.md`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/arubaos.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/arubaos.yaml

## Aruba Instant

- PEN: 14823.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.14823.1.2.` with sysDescr `ArubaOS`, `AOS-10`, or `AOS-8`.
- sysDescr pattern: LibreNMS discovery regex `/\(MODEL: (?<hardware>\S+)\), Version (?<version>\S+)/`.
- Model OID: `aiAPModelName` column `1.3.6.1.4.1.14823.2.3.3.1.2.1.1.6`.
- Serial OID: `aiAPSerialNum` column `1.3.6.1.4.1.14823.2.3.3.1.2.1.1.4`. The stored MIB describes this as the access point serial number.
- Notes: stored `A/Aruba/AI-AP-MIB.mib` defines those columns. Stored `ARUBA-MIB` does not define `aiEnterpriseMibModules`. The public LibreNMS `ARUBA-MIB` defines `aiEnterpriseMibModules` as `{ arubaAp 3 }`. With that parent, `snmptranslate` resolved the serial and model columns to the OIDs above. The Aruba OID index does not currently list the Instant columns.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/aruba-instant.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/aruba-instant.yaml
- Source: A/Aruba/AI-AP-MIB.mib

## ArubaOS-CX

- PEN: 47196. IANA lists 47196 as Hewlett Packard Enterprise.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.47196.4.1.1.1`.
- sysDescr pattern: LibreNMS discovery regexes extract hardware and a version of the form `XX.XX.XX.XXXX`.
- Model OID: LibreNMS reads ENTITY-MIB `entPhysicalDescr.1` and fallback `.101001`.
- Serial OID: LibreNMS reads ENTITY-MIB `entPhysicalSerialNum.1` and fallback `.101001`.
- Firmware OID: LibreNMS reads ENTITY-MIB `entPhysicalSoftwareRev.1` and fallback `.101001`.
- Other useful OIDs: stack member serial column `arubaWiredVsfMemberSerialNum` `1.3.6.1.4.1.47196.4.1.1.3.10.0.3.1.7`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/arubaos-cx.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/arubaos-cx.yaml

## ALAXALA

- PEN: 21839, ALAXALA Networks Corporation.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.21839.1.1` for the AX router series and `1.3.6.1.4.1.21839.1.2` for the AX switch series.
- Serial OID: AX2000R chassis serial `ax2000rSerialNumber` `1.3.6.1.4.1.21839.2.1.4.1.5`. `snmptranslate` resolved instance `.0`. AX7800R BCU serial column `ax7800rBcuSerialNumber` `1.3.6.1.4.1.21839.2.1.2.2.2.1.1.34`. Chassis serial column `axChassisSerialInformation` `1.3.6.1.4.1.21839.2.4.1.1002.1.2.1.13`.
- Notes: ALAXALA modules and `OID/A/ALAXALA Networks/OIDS.csv` are already stored. LibreNMS discovery for this OS records temperature sensors and does not define a serial field.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/alaxala.yaml
- Source: OID/A/ALAXALA Networks/OIDS.csv

## Areca RAID

- PEN: 18928, Areca Technology Corporation.
- sysDescr pattern: LibreNMS matches sysDescr `Raid Subsystem V` and excludes sysObjectID `1.3.6.1.4.1.14752.1.3`.
- Model OID: `siModel` `1.3.6.1.4.1.18928.1.2.1.2`. LibreNMS also reads hardware from `1.3.6.1.4.1.18928.1.1.1.1.0` and `1.3.6.1.4.1.18928.1.2.1.1.0`.
- Serial OID: `siSerial` `1.3.6.1.4.1.18928.1.2.1.3`. LibreNMS reads instance `.0`.
- Firmware OID: `siFirmVer` `1.3.6.1.4.1.18928.1.2.1.4`. LibreNMS reads instance `.0`.
- Notes: stored `A/Areca/ARECA-SNMP-MIB.mib` defines the model, serial, and firmware scalars. `snmptranslate` resolved those instances. Pull request #14 adds Areca subsystem files, so this branch does not change Areca MIB or OID files. RAID storage is recorded because media servers use these subsystems.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/areca.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/areca.yaml
- Source: A/Areca/ARECA-SNMP-MIB.mib

## ServiceNow use

Classify Accedian from the `AEN-`, `AMN-`, or `AMO-` sysDescr prefix and read the description scalars. Classify AKCP on `1.3.6.1.4.1.3854` and confirm the IANA name before treating PEN 3854 as AKCP. Classify ArubaOS on prefix `1.3.6.1.4.1.14823.` after excluding Instant and ClearPass. Classify Aruba Instant on prefix `1.3.6.1.4.1.14823.1.2.` and walk `aiAPSerialNum`. Classify ArubaOS-CX on `1.3.6.1.4.1.47196.4.1.1.1` and read ENTITY-MIB serial. Classify ALAXALA on the router or switch series sysObjectID and read the model-specific serial object. Classify Areca from sysDescr `Raid Subsystem V` and read `siSerial`.
