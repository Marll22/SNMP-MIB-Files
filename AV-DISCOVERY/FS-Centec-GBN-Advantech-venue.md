# FS Centec, GBN, Ruijie, Advantech ICR, and related venue devices

SNMP identification notes for ServiceNow Discovery. Modules named here are already stored unless noted. Numeric OIDs are from the stored indexes, LibreNMS discovery files, and `snmptranslate` where noted. Pull request #14 updates the Grandstream, Huawei, Nokia, Moxa, Liebert, and TRedess OID indexes, so this branch does not change those files.

## FS Centec, GBN, Ruijie, and datacenter switches

- FS Centec sysObjectID: LibreNMS matches `1.3.6.1.4.1.52642.1.99`.
- FS Centec serial OID: `lswSlotSerialNo` `1.3.6.1.4.1.27975.37.1.5.1.10`. `snmptranslate` resolved instance `.1.1`.
- FS Centec model OID: `lswSlotCurrentType` `1.3.6.1.4.1.27975.37.1.5.1.4`. `snmptranslate` resolved instance `.1.1`.
- FS Centec firmware OID: `version` `1.3.6.1.4.1.27975.1.3.5`. `snmptranslate` resolved instance `.0`. LibreNMS also parses sysDescr with regex `FSOS software, (hardware_series) software ((hardware)), Version (version)`.
- FS GBN sysObjectID: LibreNMS matches `1.3.6.1.4.1.13464`. IANA lists 13464 as GCOM Technologies Co.,Ltd., formerly GREENNET TECHNOLOGY CO.,LTD. The stored GBN modules are under `T/TiNet`.
- FS GBN model OID: `productName` `1.3.6.1.4.1.13464.1.2.1.1.2.15`. `snmptranslate` resolved instance `.0` from the LibreNMS module. The stored TiNet index records the same object. The stored TiNet copy did not resolve in this pass.
- FS GBN serial OID: `prodSerialNo` `1.3.6.1.4.1.13464.1.2.1.1.2.19`. `snmptranslate` resolved instance `.0` from the LibreNMS module.
- FS GBN firmware OID: `softwareVersion` `1.3.6.1.4.1.13464.1.2.1.1.2.2`. `snmptranslate` resolved instance `.0` from the LibreNMS module.
- FS Ruijie sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.52642.1.1.10.1.` and excludes `.516`, `.805`, and `.514`.
- FS Ruijie model OID: `fsSystemSysModel` `1.3.6.1.4.1.52642.1.1.10.2.1.1.26`. `snmptranslate` resolved instance `.0`.
- FS Ruijie serial OID: `fsSystemSerialno` `1.3.6.1.4.1.52642.1.1.10.2.1.1.24`. `snmptranslate` resolved instance `.0`.
- FS Ruijie firmware OID: `fsSystemSwVersion` `1.3.6.1.4.1.52642.1.1.10.2.1.1.2`. `snmptranslate` resolved instance `.0`.
- FS datacenter switch sysObjectID: LibreNMS matches `1.3.6.1.4.1.52642.1.1.10.1.516`, `.805`, and `.514`.
- FS datacenter model OID: `fsDeviceInfoDescr` column `1.3.6.1.4.1.52642.1.1.10.2.21.1.2.1.2`. `snmptranslate` resolved instance `.1`.
- FS datacenter serial OID: `fsDeviceSerialNumber` column `1.3.6.1.4.1.52642.1.1.10.2.21.1.2.1.10`. `snmptranslate` resolved instance `.1`.
- FS datacenter firmware OID: `fsDeviceSWVersion` column `1.3.6.1.4.1.52642.1.1.10.2.21.1.2.1.8`. `snmptranslate` resolved instance `.1`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/fs-centec.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/fs-gbn.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/fs-ruijie.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/fs-switch-dc.yaml
- Source: OID/F/FS/OIDS.csv
- Source: OID/T/TiNet/OIDS.csv

## Hatteras, ULAF, Thomson, Technicolor, ICR-OS, Paradyne, and AXIS document server

- Hatteras PEN: 8550, Hatteras Networks. LibreNMS labels the OS Overture Hatteras DSLAM and matches sysDescr `HN4000-I` or `HN4000e`. No Hatteras discovery identity module was present. IANA also lists 7950 and 16943 as Overture Networks.
- ULAF PEN: 1887, Albis Technologies Ltd., formerly Siemens Switzerland Ltd. LibreNMS matches sysObjectID `1.3.6.1.4.1.1887.1.1.1.2.1.1`.
- ULAF firmware OID: `agtSWVersion` `1.3.6.1.4.1.1887.1.1.1.2.1.1`. `snmptranslate` resolved instance `.0`. The stored ULAF2 index records that object. LibreNMS discovery reads the same numeric OID as the version. The stored modules do not define a serial object in the discovery file.
- Thomson DOCSIS PEN: 2863, Thomson Inc. LibreNMS matches sysObjectID `1.3.6.1.4.1.2863.205.43014.420.4.0.82.4.5`. sysDescr regex captures `SW_REV` and `MODEL`.
- Technicolor TG MediaAccess sysObjectID: LibreNMS matches `1.3.6.1.4.1.2863.405.1`. Discovery uses the whole sysDescr as hardware. The detection text spells MediaAcces.
- ICR-OS PEN: 30140, Advantech Czech s.r.o. LibreNMS matches `1.3.6.1.4.1.30140.1`.
- ICR-OS model OID: `infoProduct` `1.3.6.1.4.1.30140.6.1`. `snmptranslate` resolved instance `.0`.
- ICR-OS serial OID: `infoSN` `1.3.6.1.4.1.30140.6.3`. `snmptranslate` resolved instance `.0`.
- ICR-OS firmware OID: `infoFirmware` `1.3.6.1.4.1.30140.6.2`. `snmptranslate` resolved instance `.0`.
- Paradyne sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.3278.1.` and labels the OS Paradyne by Zhone. IANA lists 3278 as C-COM Corporation. Zhone MXK serials remain on the Zhone row under PEN 5504. Paradyne discovery polls HDSL2-SHDSL-LINE-MIB line rates and does not name a serial object.
- AXIS network document server: LibreNMS matches sysDescr regex `^AXIS .* Network Document Server`. No private serial object was named.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/hatteras.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/ulaf.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/thomson-cm.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/tgos.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/icr-os.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/paradyne.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/axisdocserver.yaml
- Source: OID/I/ICR-OS/OIDS.csv
- Source: OID/U/Ulaf2/OIDS.csv

## Terra receivers, Televes fourth series, Zenitel, and MRV OptiDriver

- Terra receiver sysObjectID: LibreNMS matches `1.3.6.1.4.1.30631.1.8`, `.1.17`, and `.1.18`. The earlier Terra streamer row recorded the product roots and noted that a published sysObjectID walk was not found.
- Terra sdi410C serial OID: `infSerNum` `1.3.6.1.4.1.30631.1.8.4.2`. `snmptranslate` resolved instance `.0`.
- Terra sdi480 serial OID: `infSerNum` `1.3.6.1.4.1.30631.1.17.4.2`. `snmptranslate` resolved instance `.0`.
- Terra sti440 serial OID: `infSerNum` `1.3.6.1.4.1.30631.1.18.4.2`. `snmptranslate` resolved instance `.0`.
- Televes fourth-series serial OID: `serialNumber` `1.3.6.1.4.1.23180.2.1.1.2.1.6.2`. `snmptranslate` resolved instance `.0`. Firmware `softwareVersion` `1.3.6.1.4.1.23180.2.1.1.2.1.6.3` instance `.0`. Pull request #14 updates the TRedess OID index, so that index was not changed.
- Zenitel VS device: LibreNMS matches net-snmp `1.3.6.1.4.1.8072.3.2.10` and then requires `infoModelNumber.0` `1.3.6.1.4.1.26122.3.1.3.0` to be present.
- Zenitel VS model OID: `infoModelType` `1.3.6.1.4.1.26122.3.1.2`. `snmptranslate` resolved instance `.0`.
- Zenitel VS firmware OID: `infoKernelVersion` `1.3.6.1.4.1.26122.3.1.5`. `snmptranslate` resolved instance `.0`. The stored VS-DEVICE-MIB still does not define a serial object.
- Zenitel IP station: LibreNMS matches net-snmp `1.3.6.1.4.1.8072.3.2.10` and sysDescr containing `ipstation`.
- MRV OptiDriver sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.629.200.`. IANA lists 629 as NBASE Switch Communication.
- MRV OptiDriver model OID: `nbsCmmcChassisModel` column `1.3.6.1.4.1.629.200.6.1.1.3`. `snmptranslate` resolved instance `.1`.
- MRV OptiDriver serial OID: `nbsCmmcChassisSerialNum` column `1.3.6.1.4.1.629.200.6.1.1.48`. `snmptranslate` resolved instance `.1`.
- MRV OptiDriver firmware OID: `nbsCmmcSysFwVers` `1.3.6.1.4.1.629.200.2.2`. `snmptranslate` resolved instance `.0`.
- DragonWave Horizon Compact Plus model OID: `hzCpUnitAssemblyNo` `1.3.6.1.4.1.7262.2.5.1.3.1.3`. `snmptranslate` resolved instance `.0`. Serial remains `hzCpUnitSerialNo.0`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/terra-receivers.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/televes-fs.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/zenitel-vsdevice.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/mrv-od.yaml
- Source: OID/T/Terra Electronics/OIDS.csv
- Source: OID/M/MRV Communications/OIDS.csv

## Venue power, access, and radio follow-ups

- HPE managed PDU sysObjectID: LibreNMS matches `1.3.6.1.4.1.232.165.7` and `.165.11`. Model `deviceModel` `1.3.6.1.4.1.232.165.1.2.2` instance `.0`. Serial `deviceSerialNumber` `1.3.6.1.4.1.232.165.1.2.7` instance `.0`. Firmware `deviceFirmwareVersion` `1.3.6.1.4.1.232.165.1.2.3` instance `.0`. `snmptranslate` resolved those instances. IANA lists 232 as Compaq.
- HP PDU Management Module: LibreNMS matches sysDescr `HP PDU Management Module` and parses firmware from sysDescr. Discovery does not name a serial object.
- Vertiv PDU sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.21239.42.1.`. Model `productModelNumber.0`, serial `productSerialNumber.0`, and firmware `productVersion.0` are already recorded on the Geist IMD row.
- Vertiv Monitoring Gateway: LibreNMS matches PEN 476 and sysDescr `Vertiv Monitoring Gateway`. Discovery polls BOSS temperature and humidity and does not name a serial object. Pull request #14 updates the Liebert OID index, so that index was not changed.
- Moxa AWK sysObjectID: LibreNMS matches `1.3.6.1.4.1.8691.15.34`. Model `overviewModelName` `1.3.6.1.4.1.8691.15.34.1.1.1` instance `.0`. Serial `overviewSerialNumber` `1.3.6.1.4.1.8691.15.34.1.1.3` instance `.0`. Firmware `overviewFirmwareVersion` `1.3.6.1.4.1.8691.15.34.1.1.5` instance `.0`. `snmptranslate` resolved those instances. Pull request #14 changes Moxa files, so this branch does not change them.
- WTI console sysObjectID: LibreNMS matches `1.3.6.1.4.1.2634.1`. Model `environmentUnitName` column `1.3.6.1.4.1.2634.1.200.10.1.2` instance `.1`. Serial `environmentSerialNumber` column `1.3.6.1.4.1.2634.1.200.10.1.27` instance `.1`. Firmware `environmentSoftwareVersion` column `1.3.6.1.4.1.2634.1.200.10.1.28` instance `.1`. `snmptranslate` resolved those instances.
- ICT modular power sysObjectID: LibreNMS matches `1.3.6.1.4.1.39145.13`. Model `deviceModel` `1.3.6.1.4.1.39145.13.1` instance `.0`. Firmware `deviceFirmware` `1.3.6.1.4.1.39145.13.4` instance `.0`. Discovery does not name a serial object.
- ICT digital series sysObjectID: LibreNMS matches `1.3.6.1.4.1.39145.11`. Model and firmware are `deviceModel` and `deviceFirmware` on that arc. Discovery does not name a serial object.
- ICT sine wave inverter sysObjectID: LibreNMS matches `1.3.6.1.4.1.39145.12`. Hardware `deviceHardware` `1.3.6.1.4.1.39145.12.3`. Firmware `deviceFirmware` `1.3.6.1.4.1.39145.12.4`. Discovery does not name a serial object.
- Eaton SC200 sysObjectID: LibreNMS matches `1.3.6.1.4.1.1918.2.13`. IANA lists 1918 as Swichtec Power Systems. Model `system-Type` `1.3.6.1.4.1.1918.2.13.10.10.30` instance `.0`. System serial `system-Serial-Number` `1.3.6.1.4.1.1918.2.13.10.10.20` instance `.0`. Product serial `serial-Number` `1.3.6.1.4.1.1918.2.13.10.20.90` instance `.0`. Firmware `software-Version` `1.3.6.1.4.1.1918.2.13.10.20.30` instance `.0`. `snmptranslate` resolved those instances.
- Eaton SC300 sysObjectID: LibreNMS matches `1.3.6.1.4.1.1918.2.14`. Model `systemType` `1.3.6.1.4.1.1918.2.14.10.10.30` instance `.0`. System serial `systemSerialNumber` `1.3.6.1.4.1.1918.2.14.10.10.20` instance `.0`. Product serial `serialNumber` `1.3.6.1.4.1.1918.2.14.10.20.90` instance `.0`. Firmware `softwareVersion` `1.3.6.1.4.1.1918.2.14.10.20.30` instance `.0`. `snmptranslate` resolved those instances.
- Nokia ISAM sysObjectID: LibreNMS matches `1.3.6.1.4.1.637.61`. Model `eqptHolderActualType` column instance `.17` resolved as `1.3.6.1.4.1.637.61.1.23.2.1.4.17` from the LibreNMS ASAM modules. Serial `eqptHolderSerialNumber.17` resolved as `1.3.6.1.4.1.637.61.1.23.2.1.13.17`. Firmware `swEtsiVersion.0` resolved as `1.3.6.1.4.1.637.61.1.9.28.1.0`. Those ASAM modules are not stored in this repository. Pull request #14 updates the Nokia OID index, so that index was not changed.
- Grandstream HT: LibreNMS matches net-snmp `1.3.6.1.4.1.8072.3.2.10` and sysDescr regex `^Linux HT` followed by a digit. The stored HT index records `versionCore` `1.3.6.1.4.1.42397.1.2.3.2`. The stored HT MIB checked in this pass does not define a serial object. Pull request #14 updates the Grandstream OID index.
- Grandstream GWN switch: LibreNMS matches PEN 42397 and sysDescr starting `GWN`. Serial is ENTITY-MIB `entPhysicalSerialNum` instance `67108992`. Firmware is `entPhysicalSoftwareRev` on the same index. Model combines the sysDescr token with `entPhysicalFirmwareRev` instance `67108992`.
- Tait TN Admin sysObjectID: LibreNMS matches `1.3.6.1.4.1.3570.3.15`. sysDescr regex captures hardware after `Tait Communications, Core Network,`. Firmware `tnAdminTaitServiceVersion` column `1.3.6.1.4.1.3570.3.15.2.1.1.1.3`. `snmptranslate` resolved instance `.1443`. Discovery does not name a serial object.
- Huawei SMU sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.2011.6.164.` or net-snmp `1.3.6.1.4.1.8072.3.2.10` when `hwSiteDescription.0` `1.3.6.1.4.1.2011.6.164.1.1.1.4.0` starts with `HUAWEI SMU`. Firmware column `hwMonEquipSoftwareVersion` `1.3.6.1.4.1.2011.6.164.1.2.2.1.1.5`. LibreNMS reads instance `.1`. Discovery does not name a serial object. Pull request #14 updates the Huawei OID index.
- SNR ERD sysObjectID: LibreNMS matches `1.3.6.1.4.1.40418.2.6`. IANA lists 40418 as NAG LLC. Discovery polls temperature, humidity, and digital I/O. The stored SNR-ERD index does not list a chassis serial object.
- RAD RICi sysObjectID: LibreNMS matches `1.3.6.1.4.1.164.6.1.6`. IANA lists 164 as Rad Data Communications Ltd. No RICi discovery identity module was present.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/hpe-mapdu.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/moxa-awk.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/wti-console.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/eaton-sc200.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/nokia-isam.yaml

## Cooke, DPA, dBTechnologies, Outline, and Funktion-One

- Cooke Optics: /i Technology is a serial metadata protocol. The N command returns the lens serial, lens type, and firmware. Ambient Lockit+ bridges that metadata to TCP ports 3001 and 3002. No Cooke SNMP MIB was found.
- DPA N-Series: the receiver user guide documents OSC over TCP port 1993 and UDP port 1992. The receiver information page shows device type, serial number, and firmware. Bitfocus reads model and serial over that OSC connection. The N-Series user guide checked in this pass does not mention SNMP. The Harman SVSI N-Series MIB is a different product line.
- dBTechnologies: RDNet uses a proprietary serial protocol through Control 2 and Control 8. Aurora Net manages that network over Ethernet or USB. The RDNet and Aurora manuals checked in this pass do not mention SNMP.
- Outline Newton: Companion controls Newton over TCP port 6668 and UDP port 6667 and reads device name, firmware, and serial from that protocol. The Newton operating manual checked in this pass does not mention SNMP.
- Funktion-One: XO4 processors are made to Funktion-One specification by XTA and use AudioCore over RS485. F-Series amplifiers use D-Net. No Funktion-One SNMP MIB or IANA PEN was found.
- Martin Audio and Adamson recheck: the DX4.0 guide documents Tipi on TCP port 51456 and does not mention SNMP. Adamson S-Series racks use Lake and Lab.gruppen. Existing identification rows remain.
- Source: https://cookeoptics.com/i%20Technology/
- Source: https://faq.ambient.de/hc/de-de/articles/19593227438738-Record-and-broadcast-Cooke-i-Lens-Metadata-with-Lockit
- Source: https://www.bhphotovideo.com/lit_files/1265245.pdf
- Source: https://bitfocus.io/connections/dpa-wireless
- Source: https://www.dbtechnologies.com/docs/299/2878/DVA%20Network%20_Reference%20Manual%20rev%202.1.pdf
- Source: https://bitfocus.io/connections/outline-newton
- Source: https://funktion-one.com/product-system/xo4-audio-management-system/

## ServiceNow use

Classify FS Centec on `1.3.6.1.4.1.52642.1.99` and read `lswSlotSerialNo.1.1`. Classify FS GBN on `1.3.6.1.4.1.13464` and read `prodSerialNo.0`. Classify FS Ruijie on the `1.3.6.1.4.1.52642.1.1.10.1.` prefix and read `fsSystemSerialno.0`, except the three datacenter sysObjectIDs, which use `fsDeviceSerialNumber.1`. Classify ICR-OS on `1.3.6.1.4.1.30140.1` and read `infoSN.0`. Use the Cooke, DPA, dBTechnologies, Outline, and Funktion-One notes only as negative SNMP findings.
