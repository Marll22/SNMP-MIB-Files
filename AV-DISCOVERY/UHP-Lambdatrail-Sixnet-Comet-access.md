# UHP, Lambdatrail, Sixnet, Comet, CXR, HP MSM, ZyXEL NWA, and related access devices

SNMP identification notes for ServiceNow Discovery. Pull request #14 updates Moxa MIB and OID files, so this branch does not change those files. Other modules named here are already stored. Cisco PowerVu receiver identity is already recorded on the Scientific Atlanta row. Solid Optics EDFA mux identity is already recorded.

## UHP Networks VSAT

- PEN: 8000. IANA lists 8000 as Ipace Inc. LibreNMS labels the OS UHP Networks VSAT Terminal.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.8000`.
- Serial OID: `serialNumber` `1.3.6.1.4.1.8000.22.9.2`. LibreNMS reads instance `.0`. `snmptranslate` resolved that instance.
- Firmware OID: `swVersion` `1.3.6.1.4.1.8000.22.8.5`. LibreNMS reads instance `.0`. `snmptranslate` resolved that instance.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/uhp.yaml

## Lambdatrail

- PEN: 35616, Deltanet AG.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.35616`.
- Model OID: `lt2sDeviceType` `1.3.6.1.4.1.35616.5.1.2`. LibreNMS reads instance `.0`.
- Serial OID: `lt2sSerialNumber` `1.3.6.1.4.1.35616.5.1.5`. LibreNMS reads instance `.0`. The stored DeltaNet index records that object.
- Firmware OID: `lt2sFirmwareVersion` `1.3.6.1.4.1.35616.5.1.10`. LibreNMS reads instance `.0`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/lambdatrail.yaml
- Source: `OID/D/DeltaNet/OIDS.csv`

## Red Lion Sixnet

- PEN: 20540, Red Lion Controls (SIXNET).
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.20540.2.`.
- Serial OID: `serialNumber` `1.3.6.1.4.1.20540.2.1.1.4`. LibreNMS reads instance `.0`. `snmptranslate` resolved that instance. The stored MIB reports a missing `dot1xAuthConfigEntry` import, but the numeric serial still resolved.
- Firmware OID: `firmwareRevision` `1.3.6.1.4.1.20540.2.1.1.6`. LibreNMS reads instance `.0`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/sixnet.yaml

## Comet Web Sensor

- PEN: 22626, COMET SYSTEM, s.r.o.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.22626.1.`.
- Serial OID: `serialNumber` `1.3.6.1.4.1.22626.1.2.2.2`. LibreNMS reads instance `.0`. `snmptranslate` resolved that instance.
- Firmware OID: LibreNMS discovery regex `/( fw|Version) (?<version>.*)/` on sysDescr.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/websensor.yaml

## CXR Networks

- PEN: 1425, CXR.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.1425.`.
- Model OID: `productName` `1.3.6.1.4.1.1425.1040.1.1`. LibreNMS reads instance `.0`. `snmptranslate` resolved that instance.
- Firmware OID: `version` `1.3.6.1.4.1.1425.1040.1.2`. LibreNMS reads instance `.0`.
- Serial OID: LibreNMS discovery does not name a serial object.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/cxr-ts.yaml

## HP MSM

- PEN: 8744. IANA lists 8744 as Colubris Networks Inc. LibreNMS labels the OS HP MSM.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.8744.1.40` through `.1.57`, plus `.1.59` and `.1.67`.
- sysDescr pattern: LibreNMS discovery regex `/(?<hardware>MSM\S+) .* Serial number (?<serial>\S+) - Firmware version (?<version>\S+)/`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/hpmsm.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/hpmsm.yaml

## ZyXEL NWA and WBE access points

- PEN: 890, ZyXEL Communications Corp.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.890.1.15` with sysDescr starting `NWA` or `WBE`.
- Model OID: `sysProductModel` `1.3.6.1.4.1.890.1.15.3.1.11`. LibreNMS reads instance `.0`.
- Serial OID: `sysProductSerialNumber` `1.3.6.1.4.1.890.1.15.3.1.12`. LibreNMS reads instance `.0`.
- Firmware OID: `sysSwVersionString` `1.3.6.1.4.1.890.1.15.3.1.6`. LibreNMS reads instance `.0`.
- Notes: These are the same identity objects used for ZyXEL NXC controllers. The NWA rule requires the access-point sysDescr prefix.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/zyxelnwa.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/zyxelnwa.yaml

## Meraki access points

- sysDescr pattern: LibreNMS matches sysDescr starting `Meraki MR`, `Cisco Wireless CW`, or `Meraki CW`.
- Model OID: LibreNMS uses the full sysDescr as hardware.
- Serial OID: LibreNMS discovery does not name a serial object.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/merakimr.yaml

## Moxa ioLogik

- PEN: 8691, Moxa Technologies Co., Ltd.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.8691.10.`.
- Model OID: E1210 `serverModel` `1.3.6.1.4.1.8691.10.1210.2`. LibreNMS reads instance `.0`. `snmptranslate` resolved that instance. Other ioLogik models use the matching product arc, including E1211 `1.3.6.1.4.1.8691.10.1211.2`.
- Firmware OID: E1210 `firmwareVersion` `1.3.6.1.4.1.8691.10.1210.4`. LibreNMS reads instance `.0`.
- Serial OID: LibreNMS discovery does not name a serial object for ioLogik.
- Notes: Pull request #14 updates Moxa files. This branch does not change them.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/iologik.yaml

## Morningstar MPPT

- PEN: 33333, Morningstar Corporation.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.33333` and requires the product `subModel` to contain `MPPT`.
- Serial OID: product `serialNumber` objects. TriStar MPPT serial is `1.3.6.1.4.1.33333.2.2`. GenStar serial is `1.3.6.1.4.1.33333.10.2`. SunSaver MPPT serial is `1.3.6.1.4.1.33333.3.2`. ProStar MPPT serial is `1.3.6.1.4.1.33333.5.2`. TriStar MPPT 600V serial is `1.3.6.1.4.1.33333.7.2`. LibreNMS reads instance `.0`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/morningstar-mppt.yaml
- Source: `OID/M/Morningstar/OIDS.csv`

## Himoinsa generator sets

- PEN: 41809. IANA lists 41809 as Dismuntel S.A.L. LibreNMS labels the OS Himoinsa Generator Sets.
- sysDescr pattern: LibreNMS matches sysDescr `C2LAN SNMP`.
- Firmware OID: `version` `1.3.6.1.4.1.41809.2.51`. LibreNMS reads that object. The stored index types it as INTEGER. `snmptranslate` resolved instance `.0`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/himoinsa-gensets.yaml

## DPS Telecom NetGuardian

- PEN: 2682, DPS Inc.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.2682`.
- Model OID: `dpsRTUModel` `1.3.6.1.4.1.2682.1.2.1.2`. LibreNMS reads instance `.0`. `snmptranslate` resolved that instance.
- Firmware OID: `dpsRTUFirmwareVersion` `1.3.6.1.4.1.2682.1.2.1.3`. LibreNMS reads instance `.0`.
- Serial OID: the stored DPS index checked in this pass does not define a serial object.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/netguardian.yaml

## Papouch, Occam, and Emerson NetSure

- Papouch QUIDO: LibreNMS matches sysObjectID `.0.9.43.6.1.4.1` with sysDescr `Quidos`. Temperature column is `1.3.6.1.4.1.18248.16.1.1`. IANA lists 18248 as PaPouch elektronika. The detection sysObjectID uses the leading `.0.9` form printed by LibreNMS.
- Papouch TME: the same detection sysObjectID with sysDescr `TME`.
- Occam / Calix B6: LibreNMS matches prefix `1.3.6.1.4.1.6066.1.`. IANA lists 6066 as Occam Networks, Inc. Serial `entitySerialNum` is `1.3.6.1.4.1.6066.2.1.3.1.1.6`. Firmware `entitySoftwareRev` is `1.3.6.1.4.1.6066.2.1.3.1.1.9`. LibreNMS reads instance `.0`. `snmptranslate` resolved both instances. Calix AXOS rows remain separate.
- Emerson NetSure: LibreNMS matches `1.3.6.1.4.1.885.3`. IANA lists 885 as RELTEC Corporation. Discovery does not name a serial object.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/papouch-quido.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/occamos.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/netsure.yaml

## ServiceNow use

Classify UHP on PEN 8000 and read `serialNumber.0`. Classify Lambdatrail on PEN 35616 and read `lt2sSerialNumber.0`. Classify Sixnet on prefix `1.3.6.1.4.1.20540.2` and read `serialNumber.0`. Classify HP MSM from the sysDescr serial capture. Classify ZyXEL NWA on sysObjectID `1.3.6.1.4.1.890.1.15` plus the NWA or WBE sysDescr prefix. Classify Occam B6 on prefix `1.3.6.1.4.1.6066.1` and read `entitySerialNum.0`.
