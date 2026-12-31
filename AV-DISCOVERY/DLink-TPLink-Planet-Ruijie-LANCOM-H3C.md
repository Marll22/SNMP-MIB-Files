# D-Link, TP-Link, PLANET, Ruijie, LANCOM, and H3C

SNMP identification notes for ServiceNow Discovery. Pull request #14 changes D-Link and PLANET files, so this branch does not change those files.

## D-Link

- PEN: 171.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.171.10.` and excludes `1.3.6.1.4.1.171.10.37.`.
- sysDescr pattern: LibreNMS discovery regex `/(D-Link )?(?<hardware>\S+) (?<version>[0-9][0-9A-Za-z.]*)?/`.
- Serial OID: LibreNMS reads `swUnitMgmtSerialNumber` `1.3.6.1.4.1.171.12.11.1.9.4.1.17` instance `.1`, and `agentSerialNumber` `1.3.6.1.4.1.171.12.1.1.12` instance `.0`.
- Firmware OID: LibreNMS reads `dEntityExtVersionRuntime` instance `.1`, RMON `1.3.6.1.2.1.16.19.2.0`, and `1.3.6.1.4.1.171.12.11.1.9.4.1.11` instance `.1`.
- Notes: Pull request #14 changed a D-Link MIB and the D-Link OID index. This branch does not change those files.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/dlink.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/dlink.yaml

## TP-Link

- PEN: 11863. A second LibreNMS rule matches sysObjectID `1.3.6.1.4.1.16972` with sysDescr regex `Build \d+ Rel`.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.11863.`.
- Model OID: LibreNMS discovery reads RMON `1.3.6.1.2.1.16.19.3.0`. Stored `TPLINK-SYSINFO-MIB` names hardware version `tpSysInfoHwVersion` `1.3.6.1.4.1.11863.6.1.1.5`.
- Firmware OID: LibreNMS discovery reads RMON `1.3.6.1.2.1.16.19.2.0`. Stored module names software version `tpSysInfoSwVersion` `1.3.6.1.4.1.11863.6.1.1.6`.
- Serial OID: stored `TPLINK-SYSINFO-MIB` names `1.3.6.1.4.1.11863.6.1.1.8` as `tpSysInfoUpTime`. A later public MIB copy names the same OID `tpSysInfoSerialNum`. Confirm the returned value on the device.
- MAC OID: `tpSysInfoMacAddr` `1.3.6.1.4.1.11863.6.1.1.7`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/tplink.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/tplink.yaml
- Source: OID/T/TP-Link/OIDS.csv

## PLANET

- PEN: 10456.
- sysObjectID: LibreNMS matches prefixes `1.3.6.1.4.1.10456.1.`, `1.3.6.1.4.1.10456.6.`, and `1.3.6.1.4.1.10456.9.`.
- sysDescr pattern: LibreNMS discovery regex `/PLANET,?\s(?<hardware>[^,\s]+)(?:(?!v|V).)+(?<version>(?:v|V)\S+)?/`.
- Firmware OID: LibreNMS reads ENTITY-MIB `entPhysicalSoftwareRev.1`.
- Notes: Pull request #14 changed PLANET MIB files and the PLANET OID index. This branch does not change those files.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/planetos.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/planetos.yaml

## Ruijie

- PEN: 4881.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.4881.1.`.
- Model OID: `ruijieDeviceHWVersion` `1.3.6.1.4.1.4881.1.1.10.2.21.1.2.1.9`. LibreNMS reads instance `.1`.
- Serial OID: `ruijieDeviceSerialNumber` `1.3.6.1.4.1.4881.1.1.10.2.21.1.2.1.10`. LibreNMS reads instance `.1`.
- Firmware OID: `ruijieDeviceSWVersion` `1.3.6.1.4.1.4881.1.1.10.2.21.1.2.1.8`. LibreNMS reads instance `.1`.
- Other useful OIDs: fiber receive power column `ruijieFiberRXpower` `1.3.6.1.4.1.4881.1.1.10.2.105.1.1.1.76`.
- Notes: Ruijie modules and the OID index are already stored.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/ruijie.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/ruijie.yaml
- Source: OID/R/Ruijie/OIDS.csv

## LANCOM

- PEN: 2356.
- sysObjectID: LibreNMS matches prefixes `1.3.6.1.4.1.2356.600.6.` and `1.3.6.1.4.1.2356.11.8.`.
- Model OID: `lcsFirmwareVersionTableEntryModule` `1.3.6.1.4.1.2356.11.3.1.1.2`. LibreNMS reads instance `eIfc`. `snmptranslate` resolved that instance to `.1`.
- Serial OID: `lcsFirmwareVersionTableEntrySerialNumber` `1.3.6.1.4.1.2356.11.3.1.1.4`. LibreNMS reads instance `eIfc`, resolved to `.1`.
- Firmware OID: `lcsFirmwareVersionTableEntryVersion` `1.3.6.1.4.1.2356.11.3.1.1.3`.
- Notes: Product-specific LANCOM MIBs repeat the same object names under other branches. LANCOM modules and the OID index are already stored.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/lcos.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/lcos.yaml
- Source: OID/L/LANCOM/OIDS.csv

## H3C and HPE Comware

- PEN: 25506.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.25506.`.
- sysDescr pattern: LibreNMS discovery regexes extract hardware, version, and release from HPE, HP, and H3C Comware sysDescr strings.
- Serial OID: manufacturing serial column `hh3cEntityExtManuSerialNum` `1.3.6.1.4.1.25506.2.6.1.2.1.1.2`. Probe ENTITY-MIB `entPhysicalSerialNum` when populated.
- Notes: H3C modules and the OID index are already stored.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/comware.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/comware.yaml
- Source: OID/H/H3C/OIDS.csv

## ServiceNow use

Classify D-Link on prefix `1.3.6.1.4.1.171.10` after excluding `.10.37`, then read `agentSerialNumber` or `swUnitMgmtSerialNumber`. Classify TP-Link on prefix `1.3.6.1.4.1.11863` and confirm whether `1.3.6.1.4.1.11863.6.1.1.8` returns a serial or an uptime. Classify PLANET on the documented prefixes and parse sysDescr. Classify Ruijie on prefix `1.3.6.1.4.1.4881.1` and read `ruijieDeviceSerialNumber.1`. Classify LANCOM on the documented prefixes and read `lcsFirmwareVersionTableEntrySerialNumber.1`. Classify Comware on prefix `1.3.6.1.4.1.25506` and read `hh3cEntityExtManuSerialNum` or ENTITY-MIB serial.
