# Allied TQ, FortiSwitch, Inteno, Parks, ONS, FLASHWAVE, and venue follow-ups

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are from stored modules, LibreNMS discovery files, and `snmptranslate` where noted. Pull request #14 updates Fortinet MIB and OID files, so this branch does not change those files.

## Allied Telesis TQ wireless

- PEN: 207, Allied Telesis, Inc.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.207.1.13.` and excludes sysDescr `AW+`.
- Model and firmware: LibreNMS parses sysDescr with `(?<hardware>\S+) version (?<version>\S+)`.
- Serial: the TQ discovery file does not name a serial object.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/allied-tq.yaml

## Fortinet FortiSwitch

- PEN: 12356, Fortinet, Inc.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.12356.106.`.
- Serial OID: LibreNMS reads `fnSysSerial` `1.3.6.1.4.1.12356.100.1.1.1` instance `.0`, then ENTITY-MIB `entPhysicalSerialNum.1`.
- Firmware OID: `fsSysVersion` `1.3.6.1.4.1.12356.106.4.1.1`. LibreNMS reads instance `.0` and parses version with `v(?<version>[\d.]+)`. Hardware is the first token of the same object.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/fortiswitch.yaml
- Notes: Pull request #14 updates Fortinet files. This branch does not change them.

## Inteno gateway

- Detection PEN: LibreNMS matches `1.3.6.1.4.1.4413`. IANA lists 4413 as Broadcom Limited.
- Serial OID: LibreNMS reads `serialnum` `1.3.6.1.4.1.12919.12.1` instance `.0`. IANA lists 12919 as XAVi Technologies Corporation. The stored Inteno index records that object.
- Model and firmware: LibreNMS parses sysDescr with `(?<hardware>.*)_(?<version>.*)`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/inteno.yaml
- Source: OID/I/Inteno/OIDS.csv

## Parks PK700

- sysObjectID: LibreNMS matches `1.3.6.1.4.1.50224.3.1.1`. IANA lists 50224 as Shenzhen HS Fiber Communication Equipment CO.,LTD. Do not treat 50224 as a confirmed Parks registration without a device walk.
- Model OID: `deviceModel` `1.3.6.1.4.1.50224.3.1.1.19`.
- Serial OID: `serialNumber` `1.3.6.1.4.1.50224.3.1.1.20`. `snmptranslate` resolved that object.
- Firmware OID: `sysSoftversion` `1.3.6.1.4.1.50224.3.1.1.6`. Hardware `sysHWversion` is `1.3.6.1.4.1.50224.3.1.1.7`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/parks-switch.yaml
- Source: P/Parks/PARKS-PK700.mib

## NEC UNIVERGE

- PEN: 119, NEC Corporation.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.119.1.`.
- Serial: the UNIVERGE discovery file does not name a serial object.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/univerge.yaml

## Cisco TelePresence codec sysDescr

- The existing TelePresence row already records sysObjectID `1.3.6.1.4.1.5596.150.6.4.1`.
- LibreNMS vccodec discovery parses sysDescr with `SoftW: (?<version>\S+)\nMCU: (Cisco TelePresence )?(?<hardware>.*)\nDate: \S+\nS\/N: (?<serial>\S+)`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/vccodec.yaml

## Ericsson-LG iPECS

- Detection PEN: 572. IANA lists 572 as GoldStar Information & Communications, Ltd.
- iPECS ES sysObjectID: LibreNMS matches `1.3.6.1.4.1.572.17389`. Hardware is parsed from sysDescr.
- iPECS UCP sysObjectID: LibreNMS matches `1.3.6.1.4.1.572.16838`. Hardware is parsed from sysDescr.
- Serial: those discovery files do not name a serial object.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/elg-ipecs-es.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/elg-ipecs-ucp.yaml

## Advantech ADAM

- PEN: 10297, Advantech Co., Ltd.
- Classification: LibreNMS matches `1.3.6.1.4.1.10297` with sysDescr `ADAM`.
- Model OID: `ioModuleIdentify` `1.3.6.1.4.1.10297.101.1.1.1.1.3`. LibreNMS reads instance `.1`.
- Firmware OID: `firmwareVersion` `1.3.6.1.4.1.10297.101.1.2.1.1.3`. LibreNMS reads instance `.1`.
- Serial: the ADAM discovery file does not name a serial object.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/advantech-adam.yaml

## Ericsson IPOS

- PEN: 193, Ericsson AB.
- sysObjectID: LibreNMS matches values including `1.3.6.1.4.1.193.218.1.40` for Ericsson 6672 and `.1.17` for SSR 8020.
- Serial: LibreNMS reads ENTITY-MIB `entPhysicalDescr.2` and parses `SN:(?<serial>[^ ]+)`.
- Hardware: ENTITY-MIB `entPhysicalDescr.1`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/ericsson-ipos.yaml

## Cisco ONS 15454

- PEN: 3607, Cerent Corporation.
- sysObjectID: stored CERENT-GLOBAL-REGISTRY says the ONS 15454 agent returns `cerent454Node` `1.3.6.1.4.1.3607.1.20.10.10`. ONS 15327 returns `1.3.6.1.4.1.3607.1.20.10.20`. The registry text names M6 `1.3.6.1.4.1.3607.1.20.10.70` and M2 `1.3.6.1.4.1.3607.1.20.10.80`, and those descriptions say 15456-M6 and 15456-M2.
- CISCO-PRODUCTS-MIB also assigns `ciscoONS15454` `1.3.6.1.4.1.9.1.493`.
- Serial: the registry module does not define a serial object. Probe ENTITY-MIB on a live walk.
- Source: C/Cisco/CERENT-GLOBAL-REGISTRY.mib
- Source: https://raw.githubusercontent.com/cisco/cisco-mibs/main/v2/CISCO-PRODUCTS-MIB.my

## Fujitsu FLASHWAVE

- PEN: 3861, Fujitsu Network Communications, Inc.
- FLASHWAVE 4500 sysObjectID: a LibreNMS community post recorded `1.3.6.1.4.1.3861.3.4500` and sysDescr `FLASHWAVE 4500:R8.1.K`.
- FLASHWAVE 7420 sysObjectID: a Micro Focus support matrix lists `1.3.6.1.4.1.2544.1.11.1.1` for Flashwave-7420 OS 9.1.6. IANA lists 2544 as ADVA AG Optical Networking. Confirm that value on a walk before using it as a Fujitsu classifier.
- Serial: the FLASHWAVE 7500 turn-up document discusses SNMP among OSS options and does not print a serial OID. The FNC-COMMON-SYS MIB was not stored in this repository.
- Source: https://community.librenms.org/t/discovery-for-custom-device-still-categorizes-device-as-generic/20152
- Source: https://docs.microfocus.com/NOM/2017.11/Content/common/nom_device_support_matrix/DSD_FujitsuFlashwave.html

## ServiceNow use

Classify FortiSwitch on prefix `1.3.6.1.4.1.12356.106.` and read `fnSysSerial.0`. Classify Inteno on `1.3.6.1.4.1.4413` and confirm `serialnum.0` on a walk. Classify Parks PK700 on `1.3.6.1.4.1.50224.3.1.1` and read `serialNumber`, noting the IANA name for 50224. Classify ONS 15454 on `1.3.6.1.4.1.3607.1.20.10.10`. Classify FLASHWAVE 4500 on `1.3.6.1.4.1.3861.3.4500` after a walk confirms that value.
