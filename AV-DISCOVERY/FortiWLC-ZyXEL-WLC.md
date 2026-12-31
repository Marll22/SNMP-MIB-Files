# FortiWLC and ZyXEL NXC wireless controllers

SNMP identification notes for ServiceNow Discovery. Meru and ZyXEL modules and OID indexes are already stored. Pull request #14 adds Fortinet firewall MIB files, so this branch does not change those files.

## Fortinet FortiWLC and Meru controllers

- PEN: 15983. IANA lists 15983 as Meru Networks. LibreNMS labels the OS Fortinet FortiWLC. Fortinet firewalls use PEN 12356 and are documented separately.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.15983.1.1`. ManageEngine lists Meru WLC `.1.3.6.1.4.1.15983.1.1.4`, MC1000 `.1.3.6.1.4.1.15983.1.1.7.2`, MC3000 `.1.3.6.1.4.1.15983.1.1.7.4`, and MC5000 `.1.3.6.1.4.1.15983.1.1.7.6`. A LibreNMS community report recorded a Meru controller sysObjectID of `.1.3.6.1.4.1.15983.1.1.7.10`.
- Model OID: `mwSystemGeneralModel` `1.3.6.1.4.1.15983.1.1.3.1.13.2`. LibreNMS reads instance `.0`. `snmptranslate` resolved that instance. A LibreNMS test device returned `MC1550`.
- Serial OID: stored `MERU-CONFIG-CONTROLLER-MIB` defines manufacturing serial `mwWncVarsManSerialNumber` `1.3.6.1.4.1.15983.1.1.4.1.1.32` and network device id `mwWncVarsSerialNumber` `1.3.6.1.4.1.15983.1.1.4.1.1.28`. `snmptranslate` resolved both instances at `.0`. LibreNMS FortiWLC discovery does not read a serial object.
- Firmware OID: `mwSystemGeneralVersion` `1.3.6.1.4.1.15983.1.1.3.1.13.3`. LibreNMS reads instance `.0`. A LibreNMS test device returned `8.2-7MR-1`.
- Other useful OIDs: online AP count `mwSystemGeneralTotalOnlineAps` `1.3.6.1.4.1.15983.1.1.3.1.13.9`. CPU `mwSystemResourceCurCpuUsagePercentage` `1.3.6.1.4.1.15983.1.1.3.1.14.13`.
- Notes: these controllers manage access points on AV and collaboration WLANs. Meru modules are stored under `M/Meru`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/fortiwlc.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/fortiwlc.yaml
- Source: https://www.manageengine.com/network-monitoring/device-discovery/meru-performance-monitoring.html
- Source: OID/M/Meru/OIDS.csv

## ZyXEL NXC wireless controllers

- PEN: 890, ZyXEL Communications Corp.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.890.1.6` or `1.3.6.1.4.1.890.1.15` together with sysDescr starting `NXC`. The NXC2500 LibreNMS recording uses sysObjectID `1.3.6.1.4.1.890.1.15` and sysDescr `NXC2500`.
- Model OID: `sysProductModel` `1.3.6.1.4.1.890.1.15.3.1.11`. LibreNMS reads instance `.0`. Stored `ZYXEL-ES-COMMON` defines that object. `snmptranslate` resolved the instance.
- Serial OID: `sysProductSerialNumber` `1.3.6.1.4.1.890.1.15.3.1.12`. LibreNMS reads instance `.0`.
- Firmware OID: `sysSwVersionString` `1.3.6.1.4.1.890.1.15.3.1.6`. LibreNMS reads instance `.0`.
- Other useful OIDs: online AP count `capwapOnlineAP` `1.3.6.1.4.1.890.1.15.3.3.1.1`. Client count `capwapTotalStation` `1.3.6.1.4.1.890.1.15.3.3.1.4`. Active sessions `sysActiveSessionNum` `1.3.6.1.4.1.890.1.15.3.1.19`. LibreNMS documents NXC2500, NXC5200, and NXC5500 AP limits of 64, 240, and 1024.
- Notes: ZyXEL Ethernet switches use the same identity objects and are documented in the Hirschmann/Westermo/EtherWAN/ZyXEL/Iskratel notes. Classify NXC controllers on the sysDescr prefix `NXC` so they are not treated as switches or ZyWALL firewalls.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/zyxelwlc.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/zyxelwlc.yaml
- Source: OID/Z/ZyXEL/OIDS.csv

## ServiceNow use

Classify FortiWLC on sysObjectID prefix `1.3.6.1.4.1.15983.1.1`, then read `mwSystemGeneralModel.0` and `mwSystemGeneralVersion.0`. Use `mwWncVarsManSerialNumber.0` when a serial is required. Classify ZyXEL NXC on PEN 890 plus sysDescr `NXC`, then read `sysProductSerialNumber.0`.
