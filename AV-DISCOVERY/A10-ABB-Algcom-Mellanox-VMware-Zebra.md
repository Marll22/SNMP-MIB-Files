# A10, ABB, Algcom, Mellanox, VMware, Zebra, Barracuda, ATTO, Aperto, and Allot

SNMP identification notes for ServiceNow Discovery. Modules and OID indexes named here are already stored.

## A10 Networks

- PEN: 22610, A10 Networks.
- Serial OID: `axSysSerialNumber` `1.3.6.1.4.1.22610.2.4.1.6.2`. `snmptranslate` resolved instance `.0`.
- Firmware OID: `axSysPrimaryVersionOnDisk` `1.3.6.1.4.1.22610.2.4.1.1.1`. Compact-flash version `axSysPrimaryVersionOnCF` `1.3.6.1.4.1.22610.2.4.1.1.3`.
- Notes: A10 modules and `OID/A/A10 Networks/OIDS.csv` are already stored. No LibreNMS A10 OS definition was found in the local LibreNMS copy.
- Source: OID/A/A10 Networks/OIDS.csv

## ABB UPS

- PEN: 53973, ABB Power Protection SA.
- sysObjectID: LibreNMS matches generic net-snmp `1.3.6.1.4.1.8072.3.2.10` and requires `upsIdentManufacturer.0` to contain `ABB`.
- Model OID: `upsIdentModel` `1.3.6.1.4.1.53973.1.1.1.1.1.2`. LibreNMS reads instance `.0`.
- Firmware OID: `upsIdentUPSSoftwareVersion` `1.3.6.1.4.1.53973.1.1.1.1.1.3`. LibreNMS reads instance `.0`.
- Manufacturer probe: `upsIdentManufacturer` `1.3.6.1.4.1.53973.1.1.1.1.1.1`.
- Serial OID: LibreNMS ABB UPS discovery does not define a serial. InSite serial objects in the stored index include `serialNumberId1` `1.3.6.1.4.1.51055.1.316`. That InSite enterprise is separate from the modular UPS tree.
- Notes: ABB modules and `OID/A/ABB Power Protection/OIDS.csv` are already stored. `snmptranslate` resolved the model and software instances.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/abbups.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/abbups.yaml

## Algcom

- PEN: 49136, ALGcom.
- PDU sysObjectID: LibreNMS matches `1.3.6.1.4.1.49136.200`.
- Sensor sysObjectID: LibreNMS matches `1.3.6.1.4.1.49136.100`.
- Model OID: `pduDataModel` `1.3.6.1.4.1.49136.200.1.1`. LibreNMS reads instance `.0`.
- Serial OID: the stored Algcom OID index does not define a serial object.
- Other useful OIDs: bus voltage `pduDataBusVoltage` `1.3.6.1.4.1.49136.200.1.2`.
- Notes: Algcom modules and `OID/A/Algcom/OIDS.csv` are already stored. `snmptranslate` resolved `pduDataModel.0`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/algcom-pdu.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/algcom-pdu.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/algcom-sm.yaml

## Mellanox

- PEN: 33049, Mellanox Technologies LTD.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.33049.1.1.1.` and `1.3.6.1.4.1.33049.2`.
- sysDescr pattern: LibreNMS discovery regex `/[, ](?<hardware>\S+),SWv(SX)?(?<version>.*)/`.
- Serial OID: `serialNumber` `1.3.6.1.4.1.33049.2.1.1.1.2`. `snmptranslate` resolved instance `.0`.
- Notes: Mellanox modules and `OID/M/Mellanox/OIDS.csv` are already stored. These switches are used on media and storage networks.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/mellanox.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/mellanox.yaml

## VMware ESXi

- PEN: 6876, VMware Inc.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.6876.4.1`.
- Model OID: LibreNMS reads ENTITY-MIB `entPhysicalDescr.1`. Product name `vmwProdName` `1.3.6.1.4.1.6876.1.1`.
- Serial OID: LibreNMS reads ENTITY-MIB `entPhysicalSerialNum.1`.
- Firmware OID: `vmwProdVersion` `1.3.6.1.4.1.6876.1.2`. Build `vmwProdBuild` `1.3.6.1.4.1.6876.1.4`. LibreNMS reads instance `.0`.
- Notes: VMware modules and `OID/V/VMware/OIDS.csv` are already stored. `snmptranslate` resolved the version and build instances. ESXi hosts run media and control workloads.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/vmware-esxi.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/vmware-esxi.yaml

## Zebra

- PEN: 10642, Zebra Technologies Corporation. LibreNMS also matches prefix `1.3.6.1.4.1.683.`, which IANA lists as Extended Systems, Inc.
- Model OID: LibreNMS reads `ESI-MIB::genProductNumber.0` `1.3.6.1.4.1.683.1.4` and `zql-device-product-name` `1.3.6.1.4.1.10642.200.19.7`.
- Serial OID: LibreNMS reads `ESI-MIB::genSerialNumber.0` `1.3.6.1.4.1.683.1.5` and `zbrGeneralUniqueId` `1.3.6.1.4.1.10642.1.9`. Power serial `zbrPowerSerialNumber` `1.3.6.1.4.1.10642.2.3.27`.
- Firmware OID: LibreNMS reads `ESI-MIB::genVersion.0` `1.3.6.1.4.1.683.1.9` and `zbrGeneralFirmwareVersion` `1.3.6.1.4.1.10642.1.2`.
- Notes: Zebra modules and `OID/Z/Zebra/OIDS.csv` are already stored. `snmptranslate` resolved the Zebra and Extended Systems instances. Label printers are used for asset tags in AV facilities.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/zebra.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/zebra.yaml

## Barracuda

- PEN: 10704 is Barracuda Networks AG. PEN 20632 is Barracuda Networks, Inc.
- NG Firewall sysObjectID: LibreNMS matches `1.3.6.1.4.1.10704.1`. A second rule matches sysDescr `Barracuda Firewall` or `Barracuda NG Firewall`.
- Serial OID: WAF serial `systemSerialNumber` `1.3.6.1.4.1.20632.8.28` in stored `BWS-MIB`.
- Notes: Barracuda modules and `OID/B/Barracuda/OIDS.csv` are already stored.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/barracudangfirewall.yaml
- Source: OID/B/Barracuda/OIDS.csv

## ATTO, Aperto, and Allot

- ATTO PEN: 4547, ATTO Technology, Inc. Serial `serialNumber` `1.3.6.1.4.1.4547.2.3.1.9` in stored `ATTO6500N-MIB`.
- Aperto PEN: 4325, Aperto Networks. Hardware serial `aniDevHwSerialNum` `1.3.6.1.4.1.4325.2.3.4`.
- Allot PEN: 2603, Allot Communications. Box serial `alBoxSerialNumber` `1.3.6.1.4.1.2603.5.2.6.12`. Board serial column `alBoardSerialNumber` `1.3.6.1.4.1.2603.5.2.6.20.1.1.3`.
- Notes: these OID indexes are already stored. No LibreNMS discovery serial rule was checked for these three in this pass.
- Source: OID/A/ATTO/OIDS.csv
- Source: OID/A/Aperto Networks/OIDS.csv
- Source: OID/A/Allot Communications/OIDS.csv

## ServiceNow use

Classify ABB UPS only after `upsIdentManufacturer` contains `ABB`, because sysObjectID is the generic net-snmp value. Classify Algcom PDU on `1.3.6.1.4.1.49136.200` and read `pduDataModel`. Classify Mellanox on the documented prefixes and parse sysDescr for hardware and software. Classify ESXi on `1.3.6.1.4.1.6876.4.1` and read ENTITY-MIB serial plus `vmwProdVersion`. Classify Zebra on prefix `1.3.6.1.4.1.10642.` or the Extended Systems prefix, and read `zbrGeneralUniqueId`.
