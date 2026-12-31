# Cisco Small Business, SmartAX, ADVA FSP 150, Cambium PTP, and related venue devices

SNMP identification notes for ServiceNow Discovery. Pull request #14 updates Huawei, ADVA, Cambium, and Cisco OID indexes, so this branch does not change those files. Numeric OIDs below were resolved with `snmptranslate` or taken from the stored OID indexes and LibreNMS discovery files. Cisco PowerVu, TelePresence codec, ADVA OSA, and Zenitel identity are already recorded.

## Cisco Small Business switches

- PEN: Cisco enterprise 9. LibreNMS also matches Linksys prefix `1.3.6.1.4.1.3955.6`. IANA lists 3955 as Linksys.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.9.6.1.` or `1.3.6.1.4.1.3955.6.`, excluding SPA `1.3.6.1.4.1.9.6.1.23.1.1.1`, WAP prefixes `.31.`, `.32.`, and `.34.`, and wireless controller prefix `.37.`. Additional rules match sysDescr `Catalyst 1200 Series`, `Catalyst 1300 Series`, and `Catalyst 1300X Series`, sysDescr starting `Linksys SLM`, and sysObjectID `1.3.6.1.4.1.9.1.1058` through `.1064`, plus `.1176` and `.1177`.
- Model OID: `rlPhdUnitGenParamModelName` column `1.3.6.1.4.1.9.6.1.101.53.14.1.11`. LibreNMS reads instance `.1`. The stored Cisco index records that column. `snmptranslate` did not resolve the name because `CISCOSB-Physicaldescription-MIB` failed to adopt.
- Serial OID: `rlPhdUnitGenParamSerialNum` column `1.3.6.1.4.1.9.6.1.101.53.14.1.5`. LibreNMS reads instance `.1`. The stored Cisco index records that column.
- Firmware OID: `rlPhdUnitGenParamSoftwareVersion` column `1.3.6.1.4.1.9.6.1.101.53.14.1.2`. The stored Cisco index records that column.
- Other useful OIDs: service tag column `rlPhdUnitGenParamServiceTag` `1.3.6.1.4.1.9.6.1.101.53.14.1.7`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/ciscosb.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/ciscosb.yaml
- Source: `OID/C/Cisco/OIDS.csv`

## Huawei SmartAX

- PEN: 2011, HUAWEI Technology Co.,Ltd.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.2011.2.80.8`, `1.3.6.1.4.1.2011.2.115`, `1.3.6.1.4.1.2011.2.123`, `1.3.6.1.4.1.2011.2.133`, and `1.3.6.1.4.1.2011.2.248`.
- sysDescr pattern: LibreNMS also matches sysDescr `Huawei Integrated Access Software`.
- Model OID: LibreNMS reads ENTITY-MIB `entPhysicalDescr.36` or `entPhysicalDescr.888624` and captures the text before the first comma.
- Serial OID: LibreNMS reads `hwBackplanePhySerialNum.0`. The LibreNMS Huawei MIB defines that column at `1.3.6.1.4.1.2011.6.3.3.1.1.9`. `snmptranslate` against that MIB resolved instance `.0` as `1.3.6.1.4.1.2011.6.3.3.1.1.9.0`. The repository copy of `HUAWEI-DEVICE-MIB` checked in this pass does not define `hwBackplanePhySerialNum`. Pull request #14 updates the Huawei OID index, and that index did not list this object in the copy checked.
- Firmware OID: LibreNMS reads `hwSysVersionVrcb.0`. The LibreNMS Huawei MIB defines that object at `1.3.6.1.4.1.2011.6.3.1.999` and describes it as the device MIB build version. `snmptranslate` resolved instance `.0`.
- SmartAX MDU sysObjectID: LibreNMS matches `1.3.6.1.4.1.2011.2.185`. No SmartAX MDU discovery file was present in the local LibreNMS copy checked.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/smartax.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/smartax.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/smartax-mdu.yaml

## ADVA FSP 150

- PEN: 2544, ADVA AG Optical Networking.
- FSP 150CC sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.2544.1.12.1.1.` and excludes sysDescr `FSP150CM-HUB`.
- FSP 150CC model OID: LibreNMS combines ENTITY-MIB `entPhysicalName.1` and `entPhysicalHardwareRev.1`.
- FSP 150CC serial OID: ENTITY-MIB `entPhysicalSerialNum.1` `1.3.6.1.2.1.47.1.1.1.1.11.1`.
- FSP 150CC firmware OID: ENTITY-MIB `entPhysicalSoftwareRev.1` `1.3.6.1.2.1.47.1.1.1.1.10.1`.
- FSP 150CP sysObjectID: LibreNMS matches `1.3.6.1.4.1.2544.1.10.1.1`. No FSP 150CP discovery file was present in the local LibreNMS copy checked.
- Notes: Pull request #14 updates ADVA MIB and OID files. This branch does not change those files.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/adva_fsp150.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/adva_fsp150.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/adva-fsp150cp.yaml

## Cambium PTP 500, PTP 600, and PTP 800

- PEN: 17713, Cambium Networks. Pull request #14 updates the Cambium OID index.
- PTP 500 sysObjectID: LibreNMS matches `1.3.6.1.4.1.17713.5`. LibreNMS labels the OS Cambium PTP 300/500.
- PTP 500 model OID: `productName` `1.3.6.1.4.1.17713.5.8.3`. `snmptranslate` resolved instance `.0`. LibreNMS discovery uses sysDescr hardware capture and `masterSlaveMode.0`.
- PTP 500 firmware OID: `softwareVersion` `1.3.6.1.4.1.17713.5.19.1`. `snmptranslate` resolved instance `.0`.
- PTP 600 sysObjectID: LibreNMS matches `1.3.6.1.4.1.17713.6`.
- PTP 600 model OID: `productName` `1.3.6.1.4.1.17713.6.8.3`. `snmptranslate` resolved instance `.0`.
- PTP 600 firmware OID: `softwareVersion` `1.3.6.1.4.1.17713.6.19.1`. `snmptranslate` resolved instance `.0`.
- PTP 800 sysObjectID: LibreNMS matches `1.3.6.1.4.1.17713.8`.
- PTP 800 model OID: `productName` `1.3.6.1.4.1.17713.8.8.3`. `snmptranslate` resolved instance `.0`. LibreNMS discovery regex is `/Cambium (?<hardware>.*) Wireless.* (?<version>\S+)$/`.
- PTP 800 firmware OID: `softwareVersion` `1.3.6.1.4.1.17713.8.19.1`. `snmptranslate` resolved instance `.0`.
- PTP 800 serial OID: `rFUSerial` `1.3.6.1.4.1.17713.8.23.10`. The MIB describes it as the RFU serial number. `snmptranslate` resolved instance `.0`. LibreNMS discovery does not name a chassis serial object. The stored PTP 500 and PTP 600 modules checked in this pass do not define a serial object.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/ptp500.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/ptp600.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/ptp800.yaml
- Source: `OID/C/Cambium/OIDS.csv`

## Cisco Meraki MS

- PEN: 29671, Meraki Networks, Inc.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.29671.2.388` or sysDescr starting `Meraki MS`.
- Serial OID: LibreNMS reads ENTITY-MIB `entPhysicalSerialNum.1`.
- Model OID: LibreNMS discovery regex `/(?<hardware>[\w\-\.\_ ]+)/` on sysDescr.
- Notes: Meraki MR and CW access-point identity is already recorded. That access-point discovery does not name a serial object.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/merakims.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/merakims.yaml

## Harmonic CableOS

- PEN: 1563, Harmonic Lightwaves.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.1563`.
- Firmware OID: LibreNMS discovery regex `/COS Software,\s*Released Version\s+(?<version>[^\s]+)/i` on sysDescr.
- Serial OID: LibreNMS discovery does not name a serial object.
- Notes: DataMiner monitors Harmonic CableOS over SNMP. A public CableOS MIB file was not retrieved in this pass. ProStream identity remains on the existing Harmonic rows.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/harmonic-cableos.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/harmonic-cableos.yaml
- Source: https://docs.dataminer.services/connector/doc/Harmonic_CableOs.html

## ZTE ZXA10

- PEN: 3902. IANA lists 3902 as Zhongxing Telecom Co.,ltd. (abbr. ZTE).
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.3902.1082.`.
- sysDescr pattern: LibreNMS discovery regex `/^ZXA10 (?<hardware>C\d+), ZTE ZXA10 Software Version: (?<version>\S+)/` and `/^(?<hardware>C\d+) Version (?<version>\S+) Software/`.
- Serial OID: LibreNMS ZXA10 discovery does not name a serial object. The stored ZTE index records shelf serial `zxr10ShelfSerialNumber` for ZXR10, not for the ZXA10 access tree checked in this pass.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/zxa10.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/zxa10.yaml

## Cisco EPC

- PEN: 1429, Scientific-Atlanta, Inc.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.1429.3940.`.
- Model OID: `saHwDescrModel` `1.3.6.1.4.1.1429.78.4.1.1`. LibreNMS reads instance `.0`. `snmptranslate` resolved that instance.
- Serial OID: `saHwDescrSerialNumber` `1.3.6.1.4.1.1429.78.4.1.3`. LibreNMS reads instance `.0`. `snmptranslate` resolved that instance.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/ciscoepc.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/ciscoepc.yaml

## Argus CXRC

- PEN: 7309, Argus Technologies. LibreNMS labels the OS Alpha CXRC Controller and uses mib_dir alpha.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.7309.4`.
- Model OID: `dcPwrSysSystemType` `1.3.6.1.4.1.7309.4.1.2.8`. LibreNMS reads instance `.0`. The stored Argus index records that object.
- Firmware OID: `dcPwrSysSoftwareVersion` `1.3.6.1.4.1.7309.4.1.2.11`. LibreNMS reads instance `.0`.
- Serial OID: LibreNMS discovery does not name a serial object.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/cxrc.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/cxrc.yaml

## E3 Meter

- PEN: 21695, net-track GmbH. LibreNMS labels the OS E3 Meter and uses mib_dir riedo.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.21695.1.`.
- Firmware OID: `e3ConcentratorFWVersion` `1.3.6.1.4.1.21695.1.10.1.1`. `snmptranslate` resolved instance `.0`.
- DataConcentrator sysObjectID: LibreNMS matches `1.3.6.1.4.1.21695.1401`. Model column `e3IpsModel` is `1.3.6.1.4.1.21695.1.10.3.1.3`.
- Serial OID: LibreNMS discovery does not name a serial object.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/e3meter.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/e3meter.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/e3meterdc.yaml

## Sinetica UPS

- sysDescr pattern: LibreNMS matches `/^Sinetica UPSController./`.
- sysDescr discovery regex: `/OS (?<version>\S+),  .*H\/w (?<hardware>\S+)/`.
- Other useful OIDs: LibreNMS polls UPS values under `1.3.6.1.4.1.13891.101`. IANA lists 13891 as The Advantage Group. LibreNMS uses mib_dir mitsubishi. The stored Mitsubishi module is `MITSUBISHI-UPS-MIB`.
- Serial OID: LibreNMS discovery does not name a serial object.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/sinetica.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/sinetica.yaml

## Vubiq Networks

- PEN: 46330, Vubiq Networks.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.46330.1`.
- Serial OID: no LibreNMS discovery file was present in the local copy checked. The stored Vubiq index records the detection sysObjectID only.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/vubiq.yaml

## GE Pulsar

- PEN: 10520. IANA lists 10520 as Marc Hirsch. LibreNMS labels the OS GE Pulsar and uses mib_dir gepower.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.10520.2.1.3`.
- Other useful OIDs: system status `ne843Dc1Rss` `1.3.6.1.4.1.10520.2.1.3.1.13`. `snmptranslate` resolved instance `.0`. The stored GE Power index records that object.
- Serial OID: LibreNMS discovery does not name a serial object.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/gepulsar.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/gepulsar.yaml

## PIKTIME OBA

- PEN: 49224, PikTime Systems Sp. z o.o.
- sysObjectID: LibreNMS matches net-snmp `1.3.6.1.4.1.8072.3.2.10` and then reads `osttDevGenSysType.0`, requiring the value to contain `edfa-oba32`.
- Model OID: `osttDevGenSysType` `1.3.6.1.4.1.49224.2.5.1.1.3.2`. `snmptranslate` resolved instance `.0`.
- Other useful OIDs: input power port A `devOBA32ObParPiA` column `1.3.6.1.4.1.49224.2.5.52.1.1.5`. Output power port A `devOBA32ObParPoA` column `1.3.6.1.4.1.49224.2.5.52.1.1.10`.
- Serial OID: LibreNMS discovery does not name a serial object.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/piktime-oba.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/piktime-oba.yaml

## Kramer Protocol 3000 serial

- PEN: 45986, Kramer Electronics Ltd.
- Serial command: the Protocol 3000 guide documents `#SN?` and a response `~nn@SN` followed by a 14-digit factory serial.
- Notes: No Kramer SNMP serial OID was published in the sources checked. Do not invent a Kramer SNMP serial OID.
- Source: https://k.kramerav.com/downloads/protocols/protocol_3000_3.0_master_user.pdf

## Crestron system MIB recheck

- PEN: 3212.
- The stored `CRESTRON-SYSTEM-MIB` defines `crestronSysMIBVersion` at `1.3.6.1.4.1.3212.6.1.1`. `snmptranslate` resolved instance `.0`. That module does not define a serial, model, or firmware object.
- An OvrC feature request says Crestron processors expose serial number and firmware version over SNMP, but it does not publish the numeric OIDs.
- Source: `C/Crestron/CRESTRON-SYSTEM-MIB.mib`
- Source: https://ovrc.canny.io/ovrc/p/add-crestron-snmp-support

## Zenitel AlphaCom detection

- PEN: 26122, Zenitel Norway AS.
- sysObjectID: LibreNMS matches net-snmp `1.3.6.1.4.1.8072.3.2.10` and then requires `1.3.6.1.4.1.26122.1.1.1.0` to be present. The stored Zenitel index names that object `nodeState`.
- Serial OID: the stored VS-DEVICE-MIB checked in this pass does not define `infoSerialNumber`. The IP-station wiki page fetched in this pass lists model and version objects and does not list a serial object in the stored MIB index.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/zenitel-alphacom.yaml
- Source: https://wiki.zenitel.com/wiki/SNMP_in_AlphaCom_XE

## ServiceNow use

Classify Cisco Small Business switches on prefix `1.3.6.1.4.1.9.6.1` after excluding the WAP, SPA, and controller prefixes, then read `rlPhdUnitGenParamSerialNum.1`. Classify Huawei SmartAX on the listed sysObjectIDs or the Integrated Access sysDescr, then read `hwBackplanePhySerialNum.0` only after a walk confirms that object exists on the target release. Classify ADVA FSP 150CC on prefix `1.3.6.1.4.1.2544.1.12.1.1` and read ENTITY-MIB serial instance `.1`. Classify Cambium PTP 500, PTP 600, and PTP 800 on sysObjectIDs `1.3.6.1.4.1.17713.5`, `.6`, and `.8`, and read `softwareVersion.0`. Classify Meraki MS on sysDescr `Meraki MS` or sysObjectID `1.3.6.1.4.1.29671.2.388` and read ENTITY-MIB serial instance `.1`. Classify Cisco EPC on prefix `1.3.6.1.4.1.1429.3940` and read `saHwDescrSerialNumber.0`. For Kramer devices that answer Protocol 3000, collect serial with `#SN?` when no SNMP serial OID is published.
