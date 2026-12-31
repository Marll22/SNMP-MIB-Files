# cnWave, UFiber, Transition, SyncServer, Eltex, and Ubiquoss

SNMP identification notes for ServiceNow Discovery. Modules named here are already stored.

## Cambium cnWave 60

- PEN: 17713.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.17713.60.1`.
- sysDescr pattern: LibreNMS discovery regex `^Cambium cnWave (?<hardware>.*) (?:Client|Distribution) Node, Version (?<version>.*)$`.
- Serial OID: not defined in the stored `TERRAGRAPH-RADIO-MIB` index.
- Other useful OIDs: RSSI column `1.3.6.1.4.1.17713.60.1.1.1.7`. SNR column `1.3.6.1.4.1.17713.60.1.1.1.6`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/cnwave60.yaml

## Ubiquiti UFiber

- PEN: 41112. A second LibreNMS rule matches sysObjectID `1.3.6.1.4.1.4413` with sysDescr `UISP Fiber OLT XGS`.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.41112.1.5` and requires `ubntModel.0` to contain `UFiber`.
- Model OID: `ubntModel` `1.3.6.1.4.1.41112.1.5.1.1`. LibreNMS reads instance `.0`.
- Serial OID: `ubntSerialNumber` `1.3.6.1.4.1.41112.1.5.1.2`. LibreNMS reads instance `.0`.
- Firmware OID: `ubntVersion` `1.3.6.1.4.1.41112.1.5.1.3`. LibreNMS reads instance `.0`.
- Notes: The same numeric objects also appear in `UBNT-EdgeMAX-MIB`. Classify UFiber only when the model string contains `UFiber`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/edgeosolt.yaml

## Transition Networks

- PEN: 868. IANA lists Transition Engineering Inc.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.868`.
- Model OID: LibreNMS hardware discovery reads `LLDP-MIB::lldpLocSysName.0`.
- Serial OID: media converter serial column `sfbrm100SysSerialNumber` `1.3.6.1.4.1.868.2.3.1.1.1.1.8`. Syntax is INTEGER. Chassis module serial `cpsmm100SerialNumber` `1.3.6.1.4.1.868.2.4.1.2.2.1.1.24`.
- Firmware OID: `sfbrm100SysFirmwareRevision` `1.3.6.1.4.1.868.2.3.1.1.1.1.7`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/transition.yaml

## Microsemi SyncServer

- PEN: LibreNMS matches `1.3.6.1.4.1.9070.1.2` and `1.3.6.1.4.1.39165.1.6`.
- Model OID: `etcModel` `1.3.6.1.4.1.9070.1.2.3.1.5.1.6.3`. LibreNMS also reads `ntpSysSystem` `1.3.6.1.4.1.9070.1.2.3.1.5.1.1.14`.
- Serial OID: `etcSerialNbr` `1.3.6.1.4.1.9070.1.2.3.1.5.1.6.2`.
- Firmware OID: `etcVersion` `1.3.6.1.4.1.9070.1.2.3.1.5.1.6.1`.
- Notes: SyncServer clocks are used for broadcast timing. The stored Microsemi index did not resolve the newer S650 object names.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/microsemitime.yaml

## Eltex OLT

- PEN: 35265.
- sysObjectID: LibreNMS matches LTP-8X `1.3.6.1.4.1.35265.1.22`, LTP-4X `1.3.6.1.4.1.35265.1.70`, and MA4000 `1.3.6.1.4.1.35265.1.13`.
- Firmware OID: `ltp8xFirmwareRevision` `1.3.6.1.4.1.35265.1.22.1.1.6`. LibreNMS reads instance `.0`.
- Serial OID: MA4000 unit serial `pp4SystemUnit1SerialNumber` `1.3.6.1.4.1.35265.1.13.10.15`. LTP-8X PLC board serial column `ltp8xPLCBoardStateSerialNumber` `1.3.6.1.4.1.35265.1.22.11.1.1.9`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/eltex-olt.yaml

## Ubiquoss PON

- PEN: 7800.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.7800.1`.
- Model OID: `ubiSysModel` `1.3.6.1.4.1.7800.100.1.1.2.1`.
- Serial OID: `ubiSerialNumber` `1.3.6.1.4.1.7800.100.1.1.2.5`. Older sysinfo serial column `ubiSysSerialNumber` `1.3.6.1.4.1.7800.2.100.1.1.1.6`.
- Firmware OID: `ubiSwVersion` `1.3.6.1.4.1.7800.100.1.1.2.3`.
- MAC OID: `ubiSysPhysAddress` `1.3.6.1.4.1.7800.100.1.1.2.6`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/ubiquoss-pon.yaml

## ServiceNow use

Classify cnWave on `1.3.6.1.4.1.17713.60.1` and parse hardware and version from sysDescr. Classify UFiber only when `ubntModel` contains `UFiber`, then read serial and version. Classify Transition on PEN 868. Classify SyncServer on the two timing sysObjectIDs and read `etcSerialNbr`. Classify Eltex OLT on the three sysObjectIDs. Classify Ubiquoss PON on `1.3.6.1.4.1.7800.1` and read `ubiSerialNumber`.
