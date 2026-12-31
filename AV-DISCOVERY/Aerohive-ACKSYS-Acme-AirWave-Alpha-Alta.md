# Aerohive, ACKSYS, Acme Packet, AirWave, Alpha, Alta Labs, Apple AirPort, Alteon, and Aethra

SNMP identification notes for ServiceNow Discovery. Modules named here are already stored unless noted. Pull request #14 adds Alteon Cheetah MIB files and updates `OID/A/Alteon WebSystems/OIDS.csv`, so this branch does not change those files.

## Aerohive HiveOS

- PEN: 26928, Aerohive Networks, Inc.
- sysDescr pattern: LibreNMS wireless detection regex `/^(Hive)?AP[\w-]+(?:_n)?, (HiveOS|IQ Engine)/`. Network detection matches sysObjectID `1.3.6.1.4.1.26928.1` or `1.3.6.1.4.1.4413` with sysDescr regex `/^(Aerohive )*SR[\d\w]+/`. IANA lists 4413 as Broadcom Limited.
- sysDescr discovery regex: `/^(?<hardware>.*), HiveOS (?<version>.*)$/`.
- Model OID: `ahDeviceMode` `1.3.6.1.4.1.26928.1.2.6`. LibreNMS reads instance `.0`.
- Serial OID: `ahSystemSerial` `1.3.6.1.4.1.26928.1.2.5`. LibreNMS reads instance `.0`.
- Firmware OID: `ahFirmwareVersion` `1.3.6.1.4.1.26928.1.2.12`. LibreNMS reads instance `.0`.
- Notes: Aerohive modules and `OID/A/Aerohive/OIDS.csv` are already stored. `snmptranslate` resolved the three instances.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/hiveos-wireless.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/hiveos-wireless.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/hiveos-network.yaml

## ACKSYS

- PEN: 28097, ACKSYS.
- Firmware OID: `firmwareInfo` `1.3.6.1.4.1.28097.9.10.2`. `snmptranslate` resolved instance `.0`.
- Serial OID: the stored ACKSYS OID index does not define a chassis serial object. `serialInterface` is the serial-port configuration node, not a device serial number.
- Notes: ACKSYS wireless modules and `OID/A/ACKSYS Communication/OIDS.csv` are already stored. No LibreNMS OS definition was found in the local LibreNMS copy.
- Source: OID/A/ACKSYS Communication/OIDS.csv
- Source: A/ACKSYS Communication/ACKSYS-MIB.mib

## Acme Packet

- PEN: 9148, Acme Packet.
- Product identities in stored `ACMEPACKET-PRODUCTS`: Net-Net 4250 `1.3.6.1.4.1.9148.1.1.1`, Net-Net 4500 `.1.1.2`, Net-Net 9200 `.1.2.1`, Net-Net 3800 `.1.3.1`, Net-Net 3820 `.1.3.2`, Net-Net OS `.1.4.1`, Net-Net OS VM `.1.4.2`, Net-Net 6300 `.1.5.1`.
- Serial OID: the stored Acme Packet modules checked in this pass do not define a chassis serial object. Use ENTITY-MIB `entPhysicalSerialNum` only after a walk shows the device populates it.
- Notes: Acme Packet session border controllers carry SIP and voice traffic. Modules and `OID/A/Acme Packet/OIDS.csv` are already stored.
- Source: OID/A/Acme Packet/OIDS.csv
- Source: A/Acme Packet/ACMEPACKET-PRODUCTS.mib

## AirWave

- PEN: 12028, AirWave Wireless, Inc.
- Product identities: AirWave Management Platform `1.3.6.1.4.1.12028.1.1`, OEM AMP `.1.2`, Management Link `.1.3`, SNMP library `.1.4`.
- Notes: stored modules register products and do not define device serial or firmware scalars. AirWave is the Aruba wireless management platform.
- Source: OID/A/AirWave/OIDS.csv
- Source: A/AirWave/AIRWAVE-PRODUCTS-MIB.mib

## Alpha Technologies

- PEN: 926, Alpha Technologies, Inc. LibreNMS detection uses SCTE sysObjectID `1.3.6.1.4.1.926.1.99.1.4.2`.
- Model OID: SCTE `commonModelNumber` `1.3.6.1.4.1.5591.1.3.1.3`. LibreNMS reads instance `.0`.
- Serial OID: SCTE `commonSerialNumber` `1.3.6.1.4.1.5591.1.3.1.4`. LibreNMS reads instance `.0`.
- Firmware OID: LibreNMS reads SCTE `commonVendorInfo` `1.3.6.1.4.1.5591.1.3.1.5` instance `.0`. The MIB describes that object as vendor-specific information.
- Notes: stored `S/SCTE/SCTE-HMS-COMMON-MIB.mib` did not load in `snmptranslate` because `SCTE-ROOT` was not on the search path. The numeric OIDs are from `OID/S/SCTE/OIDS.csv` and the MIB assignments. Alpha power supplies are used on cable and broadband plant that carries video.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/alpha-power.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/alpha-power.yaml
- Source: OID/S/SCTE/OIDS.csv

## Alta Labs

- PEN: 61802, Alta Labs.
- sysObjectID: LibreNMS matches generic net-snmp `1.3.6.1.4.1.8072.3.2.10`.
- sysDescr pattern: switch and router detection regexes `/^Alta Route/` and `/^Alta S/`. Access point detection regex `/^Alta AP/`. Discovery regex `/Alta (?<hardware>[^ ]+) (?<version>.+)/`.
- Serial OID: stored `ALTA-SYSTEM-MIB` defines temperature and fan tables and does not define a serial object.
- Other useful OIDs: temperature column `sysTempDegC` `1.3.6.1.4.1.61802.2.1.1.2`.
- Notes: Alta Labs modules and `OID/A/Alta Labs/OIDS.csv` are already stored.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/altalabs.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/altalabs-ap.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/altalabs.yaml

## Apple AirPort

- PEN: 63, Apple Computer, Inc.
- sysDescr pattern: LibreNMS matches `Apple AirPort`, `Apple Base Station`, and `Base Station V3.84`.
- Firmware OID: `sysConfFirmwareVersion` `1.3.6.1.4.1.63.501.3.1.5`. LibreNMS reads instance `.0`. `snmptranslate` resolved that instance.
- Serial OID: the stored AirPort OID index does not define a base-station serial object.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/airport.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/airport.yaml
- Source: OID/A/Apple AirPort/OIDS.csv

## Alteon

- PEN: 1872. IANA lists 1872 as Alteon Networks, Inc. LibreNMS labels the OS AlteonOS in the Radware group.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.1872.1.13.3.5` and prefix `1.3.6.1.4.1.1872.2.`.
- Model OID: LibreNMS hardware template uses `hwMainBoardNumber` and `hwMainBoardRevision`. The PR #14 Alteon index records `hwMainBoardNumber` as `1.3.6.1.4.1.1872.2.5.1.3.1.6`.
- Serial OID: LibreNMS reads `hwSerialNumber.0`. The PR #14 Alteon index records `hwSerialNumber` as `1.3.6.1.4.1.1872.2.5.1.3.1.18`.
- Firmware OID: LibreNMS reads `agSoftwareVersion.0`. The PR #14 index records the Cheetah object as `1.3.6.1.4.1.1872.2.5.1.1.1.10`. This branch index records an older `agSoftwareVersion` as `1.3.6.1.4.1.1872.2.1.2.1.7`.
- Notes: this branch does not store the Cheetah switch MIB. Pull request #14 adds those files and updates the Alteon OID index.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/alteonos.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/alteonos.yaml

## Aethra

- PEN: 7745, AETHRA.
- Model OID: `systemDescription` `1.3.6.1.4.1.7745.5.2.2` is a writable system description, not a confirmed model object.
- Serial OID: the stored Aethra OID index does not define a serial object.
- Notes: `A/Aethra/AETHRA-MIB.mib` and `OID/A/Aethra/OIDS.csv` are already stored. Aethra devices include video and DSL products.
- Source: OID/A/Aethra/OIDS.csv
- Source: A/Aethra/AETHRA-MIB.mib

## ServiceNow use

Classify Aerohive from the HiveOS or IQ Engine sysDescr pattern and read `ahSystemSerial`. Classify Alta Labs only after sysDescr starts with `Alta`, because sysObjectID is the generic net-snmp value. Classify Alpha power on `1.3.6.1.4.1.926.1.99.1.4.2` and read SCTE model and serial. Classify Apple AirPort from the documented sysDescr strings and read `sysConfFirmwareVersion`. Classify Alteon on the documented sysObjectID values and read `hwSerialNumber` after confirming the Cheetah MIB is the one implemented by the device.
