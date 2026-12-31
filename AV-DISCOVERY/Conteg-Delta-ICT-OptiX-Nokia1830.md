# Conteg, Delta, ICT, ATEN PDU, Gamatronic, Orvaldi, Geist RCM-O, Ciena SDS, Huawei OptiX RTN, and Nokia 1830

SNMP identification notes for ServiceNow Discovery. MIB modules and OID indexes named here are already stored. `snmptranslate` did not resolve the Huawei OptiX and Nokia 1830 names in this pass because parent modules failed to adopt, so those numeric OIDs come from the MIB comments and the stored OID indexes.

## Conteg PDU

- PEN: 28402, Conteg.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.28402.11.1`.
- Serial OID: `sdbDevIdSerialNumber` column `1.3.6.1.4.1.28402.12.1.1.2.1.1.1.6`. The stored MIB describes it as the SP serial number.
- Firmware OID: `sdbDevIdFirmwareVersion` column `1.3.6.1.4.1.28402.12.1.1.2.1.1.1.2`.
- Model OID: LibreNMS discovery does not name a model object. Device name column `sdbDevIdName` is `1.3.6.1.4.1.28402.12.1.1.2.1.1.1.10`.
- MAC OID: the stored MIB describes `sdbDevIdHardwareAddress` `1.3.6.1.4.1.28402.12.1.1.2.1.1.1.7` as a hardware serial formatted as dashed integers, not as a MAC address.
- Notes: Conteg modules and the OID index are stored under `C/Conteg`. LibreNMS Conteg discovery polls power sensors and does not read the serial column.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/conteg-pdu.yaml
- Source: OID/C/Conteg/OIDS.csv

## Delta UPS

- PEN: 2254, Delta Electronics, Inc.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.2254.2.`.
- Model OID: `dupsIdentModel` `1.3.6.1.4.1.2254.2.4.1.2`. LibreNMS also reads `dupsIdentManufacturer` `1.3.6.1.4.1.2254.2.4.1.1`.
- Firmware OID: `dupsIdentUPSSoftwareVersion` `1.3.6.1.4.1.2254.2.4.1.3`. LibreNMS reads instance `.0`.
- Serial OID: LibreNMS Delta discovery does not name a serial object, and the stored Delta OID index does not list a serial scalar.
- Notes: Delta UPS units power AV racks. Stored modules include `DELTAUPS-MIB`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/deltaups.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/deltaups.yaml
- Source: OID/D/Delta/OIDS.csv

## ICT distribution PDU

- PEN: 39145, Innovative Circuit Technology Ltd.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.39145.10`.
- Model OID: `deviceModel` `1.3.6.1.4.1.39145.10.1`. LibreNMS reads instance `.0`.
- Firmware OID: `deviceFirmware` `1.3.6.1.4.1.39145.10.4`. LibreNMS reads instance `.0`.
- Serial OID: LibreNMS ICT discovery does not name a serial object.
- Notes: stored `ICT-PDU-MIB` defines those identity objects. Other ICT families use `.11`, `.12`, and `.13`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/ict-pdu.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/ict-pdu.yaml
- Source: OID/I/ICT/OIDS.csv

## ATEN PE PDU

- PEN: 21317, ATEN INTERNATIONAL CO., LTD.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.21317.`. A second rule matches sysDescr `Aten`.
- Model OID: `modelName` `1.3.6.1.4.1.21317.1.3.2.2.2.1.1` in stored `ATEN-PE-CFG`. Device name `deviceName` is `1.3.6.1.4.1.21317.1.3.2.2.2.1.2`.
- Serial OID: the stored PE configuration MIB does not define a serial object. ATEN KVM serial values are documented separately.
- Notes: LibreNMS ATEN PDU discovery polls outlet power and does not read model or serial. KN KVM notes remain in `AV-DISCOVERY/ATEN.md`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/atenpdu.yaml
- Source: OID/A/ATEN/OIDS.csv

## Gamatronic UPS

- PEN: 6050, GAMATRONIC ELECTRONIC INDUSTRIES LTD.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.6050.5`. Stored `GAMATRONIC-MIB` assigns the module to `{ enterprises 6050 }` and `psMIB` to `{ gamatronicLTD 1 }`.
- Model OID: `psUnitPSType` `1.3.6.1.4.1.6050.1.1.4`.
- Serial OID: `psUnitSerialNumber` `1.3.6.1.4.1.6050.1.1.8`.
- Firmware OID: `psUnitSoftwareVersion` `1.3.6.1.4.1.6050.1.1.6`.
- Notes: LibreNMS has a Gamatronic detection file and no discovery file in the local copy checked here. The identity objects come from the stored MIB index.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/gamatronicups.yaml
- Source: OID/G/Gamatronic/OIDS.csv

## Orvaldi and Voltronic UPS

- LibreNMS detection sysObjectID: `1.3.6.1.4.1.43943`. IANA lists 43943 as VOLTRONIC POWER TECHNOLOGY CORP. LibreNMS labels the OS Voltronic Power UPS.
- Alternate detection: sysObjectID `1.3.6.1.4.1.8072.3.2.10` when `upsIdFWVersion.0` starts with `VER`, or sysObjectID `.0.0` with sysDescr starting `RTCS` when `upsIdProtocol.0` exists.
- Stored MIB PEN: 21111. IANA lists 21111 as Datalogic S.p.A. Stored Orvaldi modules assign that enterprise number.
- Model OID: `upsIdModelName` `1.3.6.1.4.1.21111.1.1.1.3` in the stored index. LibreNMS reads instance `.0`.
- Serial OID: `upsIdSerialNumber` `1.3.6.1.4.1.21111.1.1.1.4`. LibreNMS reads instance `.0`.
- Firmware OID: `upsIdFWVersion` `1.3.6.1.4.1.21111.1.1.1.6`. LibreNMS reads instance `.0`.
- Notes: classify on the LibreNMS sysObjectID values, and confirm the enterprise number on the live agent before using the stored 21111 identity OIDs. A walk was not available in this pass.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/orvaldi-ups.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/orvaldi-ups.yaml
- Source: OID/O/Orvaldi/OIDS.csv

## Geist RCM-O

- PEN: 21239. IANA lists 21239 as Vertiv, formerly Geist Manufacturing, Inc.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.21239.2` with sysDescr `RCM-O`.
- Model OID: `productHardware` `1.3.6.1.4.1.21239.2.1.7`. LibreNMS reads instance `.0`.
- Firmware OID: `productVersion` `1.3.6.1.4.1.21239.2.1.2`. LibreNMS reads instance `.0`.
- Serial OID: LibreNMS Geist RCM-O discovery does not name a serial object. IMD serial objects are already recorded on the Geist / Vertiv identification row.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/geist-pdu.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/geist-pdu.yaml
- Source: OID/G/Geist/OIDS.csv

## Eaton ePDU LibreNMS objects

- PEN: 534, Eaton Corporation.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.534.6.`.
- Model OID: LibreNMS reads `EATON-EPDU-MIB::partNumber.0`, with fallback `PDU-MIB::objectName.0`. The stored index records `partNumber` as column `1.3.6.1.4.1.534.6.6.7.1.2.1.3`.
- Serial OID: LibreNMS reads `serialNumber.0`. The stored index records that column as `1.3.6.1.4.1.534.6.6.7.1.2.1.4`. Fallback `PDU-MIB::serialNumber.0`.
- Firmware OID: LibreNMS reads `firmwareVersion.0`. The stored index records that column as `1.3.6.1.4.1.534.6.6.7.1.2.1.5`.
- Notes: earlier rack PDU notes recorded the same identity columns. This pass adds the LibreNMS instance `.0` and the prefix classifier.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/eatonpdu.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/eatonpdu.yaml
- Source: OID/E/Eaton/OIDS.csv

## Ciena service delivery switches

- PEN: 6141 and 1271. IANA lists 6141 as World Wide Packets and 1271 as Ciena Corporation.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.6141.1` or `1.3.6.1.4.1.1271.1`.
- Model OID: `cienaCesChassisPartNumber` `1.3.6.1.4.1.1271.2.1.5.1.1.3`. LibreNMS reads instance `.0`.
- Serial OID: `cienaCesChassisSerialNumber` `1.3.6.1.4.1.1271.2.1.5.1.1.4`. LibreNMS reads instance `.0`.
- Firmware OID: `cienaCesModuleSwRunningRelease` column `1.3.6.1.4.1.1271.2.1.2.1.2.4.2.1.2`. LibreNMS reads instance `.1.1.31`.
- Notes: stored `CIENA-CES-CHASSIS-MIB` and `CIENA-CES-MODULE-MIB` define those objects. The earlier SDS row recorded only the sysObjectID prefixes.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/ciena-sds.yaml
- Source: OID/C/Ciena/OIDS.csv

## Huawei OptiX RTN

- PEN: 2011, HUAWEI Technology Co.,Ltd.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.2011.2.25` with sysDescr `RTN`.
- sysDescr pattern: LibreNMS discovery regex `/Huawei Optix RTN (?<version>\S+)/`.
- Model OID: `optixNeDeviceType` `1.3.6.1.4.1.2011.2.25.4.30.21.1.8`. The stored MIB comment records that OID. LibreNMS reads instance `.0`. The MIB enumerates RTN models, including optixrtn910(76) and optixrtn950(77).
- Serial OID: LibreNMS reads `optixRtnOduFactoryInfo.23.255`. The stored MIB comment records the column as `1.3.6.1.4.1.2011.2.25.4.40.4.10.13.1.1`, so the instance LibreNMS reads is `1.3.6.1.4.1.2011.2.25.4.40.4.10.13.1.1.23.255`.
- Firmware OID: LibreNMS discovery uses the sysDescr version capture.
- Notes: OptiX RTN modules are stored under `H/Huawei`. Huawei VRP notes are separate.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/huawei-optixrtn.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/huawei-optixrtn.yaml

## Nokia 1830 PSS

- PEN: 7483. IANA lists 7483 as Nokia, formerly Alcatel-Lucent.
- sysObjectID: LibreNMS matches PSS32 `1.3.6.1.4.1.7483.1.3.1.2`, PSS `1.3.6.1.4.1.7483.1.3.1.6`, PSS4 `1.3.6.1.4.1.7483.1.3.1.8`, PSD `1.3.6.1.4.1.7483.1.3.1.12`, PSI `1.3.6.1.4.1.7483.1.3.1.13`, and PSIM `1.3.6.1.4.1.7483.1.3.1.14`.
- Model OID: LibreNMS reads `tnShelfRiMnemonic.1` and `tnPsdCardMnemonic.1.1`. The stored Nokia index records `tnShelfRiMnemonic` as `1.3.6.1.4.1.7483.2.2.1.1.2.1.3.1.2`.
- Serial OID: LibreNMS reads `tnShelfSerialNum.1`, `tnShelfSerialNumber.1`, `tnShelfRiSerialNumber.1`, and `tnPsdCardSerialNumber.1.1`. The stored index records `tnShelfSerialNumber` as `1.3.6.1.4.1.7483.2.2.1.1.2.1.1.1.12` and `tnShelfRiSerialNumber` as `1.3.6.1.4.1.7483.2.2.1.1.2.1.3.1.7`. The index describes `tnShelfSerialNum` as Integer32.
- Firmware OID: `tnSwNodeCommittedRelease` `1.3.6.1.4.1.7483.2.1.5.2.1.1.5`. LibreNMS reads instance `.0`.
- Notes: 1830 PSS shelves carry broadcast and venue optical services. Tropic modules are stored under `N/Nokia`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/nokia-1830.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/nokia-1830.yaml
- Source: OID/N/Nokia/OIDS.csv

## ServiceNow use

Classify Conteg on `1.3.6.1.4.1.28402.11.1` and walk `sdbDevIdSerialNumber`. Classify Delta UPS on prefix `1.3.6.1.4.1.2254.2` and read `dupsIdentModel`. Classify ICT distribution PDUs on `1.3.6.1.4.1.39145.10` and read `deviceModel` and `deviceFirmware`. Classify ATEN PE PDUs on prefix `1.3.6.1.4.1.21317` and read `modelName`. Classify Ciena SDS on the documented prefixes and read `cienaCesChassisSerialNumber.0`. Classify OptiX RTN on `1.3.6.1.4.1.2011.2.25` plus sysDescr `RTN`. Classify Nokia 1830 on the PSS sysObjectIDs and read the shelf serial objects.
