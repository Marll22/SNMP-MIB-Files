# Allied Telesis, Moxa, Meinberg, and EndRun

SNMP identification notes for ServiceNow Discovery. Modules named here are already stored. Pull request #14 changes Moxa MIB files and the Moxa OID index, so this branch does not change those files.

## Allied Telesis

- PEN: 207.
- sysObjectID: LibreNMS AlliedWare matches prefix `1.3.6.1.4.1.207.` and excludes sysDescr `AW+` and `Software (AlliedWare Plus)`. It also excludes ATI 8000S and 8000GS sysObjectIDs `1.3.6.1.4.1.207.1.4.125` through `.128` and `.143` through `.145`.
- AlliedWare Plus: LibreNMS matches prefix `1.3.6.1.4.1.207.` with sysDescr `AW+` or `Software (AlliedWare Plus)`.
- Serial OID: AlliedWare serial `atiSysSerialno` `1.3.6.1.4.1.207.8.3.1.1`. AlliedWare Plus board serial column `rscBoardSerialNumber` `1.3.6.1.4.1.207.8.4.4.3.21.1.1.8`.
- Model OID: board name column `rscBoardName` `1.3.6.1.4.1.207.8.4.4.3.21.1.1.4`.
- Other useful OIDs: pluggable receive power column `atPluggableDiagRxPowerStatusReading` `1.3.6.1.4.1.207.8.4.4.3.28.1.5.1.3`.
- Notes: Allied Telesis modules and OID indexes are already stored under `A/Allied Telesis` and `A/Allied Telesis AW+`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/allied.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/awplus.yaml
- Source: OID/A/Allied Telesis/OIDS.csv

## Moxa EtherDevice

- PEN: 8691, Moxa Technologies.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.8691.7.`.
- Model OID: EDS-G508E `switchModel` `1.3.6.1.4.1.8691.7.69.1.2`. LibreNMS reads product-specific `switchModel` objects.
- Serial OID: EDS-G508E `serialNumber` `1.3.6.1.4.1.8691.7.69.1.78`. EDS-G512E serial is `1.3.6.1.4.1.8691.7.70.1.78`. EDS-510E serial is `1.3.6.1.4.1.8691.7.84.1.78`.
- Firmware OID: EDS-G508E `firmwareVersion` `1.3.6.1.4.1.8691.7.69.1.4`.
- Notes: Serial and firmware object numbers differ by product MIB. Probe the product MIB that matches the sysObjectID. Moxa industrial switches are used in venue and broadcast plants.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/moxa-etherdevice.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/moxa-etherdevice.yaml
- Source: OID/M/Moxa/OIDS.csv

## Meinberg

- PEN: 5597, Meinberg Funkuhren.
- LANTIME v6 sysObjectID: LibreNMS matches `1.3.6.1.4.1.5597.3`.
- LANTIME serial OID: `mbgLtNgSerialNumber` `1.3.6.1.4.1.5597.30.0.0.3`. LibreNMS reads instance `.0`.
- LANTIME firmware OID: `mbgLtNgFirmwareVersion` `1.3.6.1.4.1.5597.30.0.0.2`. LibreNMS reads instance `.0`.
- microSync sysObjectID: LibreNMS matches `1.3.6.1.4.1.5597.7`.
- microSync useful OIDs: system sync state `mbgOsSysrefGlbStateSysSync` `1.3.6.1.4.1.5597.7.2.4.2.1.5`. Receiver state column `mbgOsReceiverState` `1.3.6.1.4.1.5597.7.2.3.1.1.3`.
- Notes: Meinberg clocks are used as broadcast and venue timing references. Meinberg modules and the OID index are already stored.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/mbg-ltos6.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/mbg-ltos6.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/mbg-meinbergos.yaml
- Source: OID/M/Meinberg/OIDS.csv

## EndRun

- PEN: 13827.
- sysObjectID: LibreNMS matches generic net-snmp `1.3.6.1.4.1.8072.3.2.10` and then requires a private version string. Tempus LX CDMA uses `1.3.6.1.4.1.13827.5.0.11.0` containing `Tempus LX CDMA`. Sonoma uses `1.3.6.1.4.1.13827.12.1.16.0` containing `Sonoma_D12`. Meridian II uses `1.3.6.1.4.1.13827.14.1.16.0` containing `MeridianII`.
- Firmware OID: the same version objects. Stored names are `cntpVersion` and `gntpVersion`.
- Serial OID: LibreNMS discovery reads `SNMPv2-MIB::snmpSetSerialNo.0`. Confirm that value on the device before using it as a hardware serial.
- Notes: EndRun modules and the OID index are already stored.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/endrun.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/endrun.yaml
- Source: OID/E/EndRun/OIDS.csv

## ServiceNow use

Classify AlliedWare and AlliedWare Plus on PEN 207 plus the documented sysDescr strings, then read `atiSysSerialno` or `rscBoardSerialNumber`. Classify Moxa on prefix `1.3.6.1.4.1.8691.7` and read the product serial object. Classify Meinberg LANTIME on `1.3.6.1.4.1.5597.3` and read `mbgLtNgSerialNumber`. Classify EndRun only after the private version string matches.
