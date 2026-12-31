# ECI Apollo, ADC FlexWave, FiberHome, and Microsens

SNMP identification notes for ServiceNow Discovery. The MIB modules and OID indexes named here are already stored.

## Ribbon / ECI Apollo

- PEN: 5395. IANA lists Laurel Networks, Inc. The stored `ECI-SMI` uses enterprise 5395 for ECI Telecom.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.5395.1.1.1.1.5` for SR9608 and `1.3.6.1.4.1.5395.1.1.1.1.14` for SR9603.
- Model OID: LibreNMS reads `apolloShelfType.s0`. Shelf type column `1.3.6.1.4.1.5395.3.7.2.1.2`. Card type column `apolloCardType` `1.3.6.1.4.1.5395.3.7.3.1.3`.
- Serial OID: APOLLO-MIB shelf and card tables checked in the OID index do not define a serial object. Probe ENTITY-MIB `entPhysicalSerialNum` when the chassis populates it.
- Firmware OID: LibreNMS parses sysDescr with `Software Release\s*:\s*(?<version>\S+)`.
- Other useful OIDs: shelf operational status `1.3.6.1.4.1.5395.3.7.2.1.5`. Transceiver receive power `1.3.6.1.4.1.5395.3.7.5.1.5`.
- Notes: `APOLLO-MIB` and `ECI-SMI` are stored under `E/ECI Telecom`. LibreNMS added Apollo support in release 26.12.0.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/apollo.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/apollo.yaml
- Source: OID/E/ECI Telecom/OIDS.csv

## ADC FlexWave

- PEN: 2014, ADC Telecommunications, Inc.
- Model OID: host system card part number `fwuHstSysCardRIADCPartNumber` `1.3.6.1.4.1.2014.15.2.1.1.7.1.1`.
- Serial OID: `fwuHstSysCardRISerialNumber` `1.3.6.1.4.1.2014.15.2.1.1.7.1.2`. Host SE RF serial `fwuHstSERFRISerialNumber` `1.3.6.1.4.1.2014.15.2.1.1.2.1.1.13`.
- Firmware OID: not identified in the stored index in this pass.
- Notes: FlexWave is an in-building RF / DAS platform. Modules are stored under `A/ADC Telecommunications`.
- Source: OID/A/ADC Telecommunications/OIDS.csv

## FiberHome

- PEN: stored FiberHome modules use 3807, 5875, 27514, and 58198. IANA lists 3807 as Wuhan Research Institute of Posts and Telecommunications, 5875 as China Advanced Info-Optical Network (CAINONET), and 58198 as FiberHome Supermicro Information Technology Co., LTD.
- Model OID: `msppDevDescr` `1.3.6.1.4.1.3807.1.8012.2.1.2`.
- Serial OID: `msppDevSerialNum` `1.3.6.1.4.1.3807.1.8012.2.1.39`.
- Firmware OID: `msppDevSwVersion` `1.3.6.1.4.1.3807.1.8012.2.1.4`.
- MAC OID: `msppDevMac` `1.3.6.1.4.1.3807.1.8012.2.1.1`.
- Other useful OIDs: GEPON manager card software `mgrCardSoftwareVession` `1.3.6.1.4.1.5875.800.3.9.8.1.1.3`.
- Source: OID/F/FiberHome/OIDS.csv

## Microsens

- PEN: 3181, MICROSENS GmbH & Co. KG.
- Model OID: `factoryArticleNumber` `1.3.6.1.4.1.3181.10.6.1.32.1`.
- Serial OID: `factorySerialNumber` `1.3.6.1.4.1.3181.10.6.1.32.2`. Module inventory serial `moduleInventorySerialNumber` `1.3.6.1.4.1.3181.10.6.1.94.101.1.7`.
- Firmware OID: `agentFirmware` `1.3.6.1.4.1.3181.10.3.2.1`.
- MAC OID: `factoryDeviceMac` `1.3.6.1.4.1.3181.10.6.1.32.3`.
- Notes: Microsens industrial and optical switches are used in venue and campus AV networks. Modules are stored under `M/Microsens`.
- Source: OID/M/Microsens/OIDS.csv

## AudioCodes sysObjectID

- LibreNMS detection matches sysObjectID `1.3.6.1.4.1.5003.8.1.1`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/audiocodes.yaml

## ServiceNow use

Classify Apollo SR9608 on `1.3.6.1.4.1.5395.1.1.1.1.5` and SR9603 on `1.3.6.1.4.1.5395.1.1.1.1.14`. Read shelf type and parse software release from sysDescr. Classify ADC FlexWave from PEN 2014 and read the host system card serial. Classify FiberHome devices that answer `msppDevSerialNum`. Classify Microsens G6 devices from `factorySerialNumber` and `factoryArticleNumber`.
