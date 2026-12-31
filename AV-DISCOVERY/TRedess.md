# TRedess

SNMP identification notes for ServiceNow Discovery. Every OID below is taken from the stored TRedess MIBs or the cited source. `TREDESS-DVBT-MIB` is tracked on pull request #14.

TRedess objects sit under TELEVES S.A. PEN 23180.

## Fourth Series transmitters

- PEN: 23180
- Notes: The repository already stores `T/TRedess/TREDESS-FS-MIB.mib`. LibreNMS publishes the same module. The Fourth Series manual says the device stores a proprietary MIB and IRT MIBs, supports SNMPv1 and SNMPv2c on UDP port 161, and can send traps to up to four destinations. Read and write communities are configured on the device.
- Source: https://github.com/librenms/librenms/blob/master/mibs/tredess/TREDESS-FS-MIB

## Earlier DVB-T transmitters and gap fillers

- PEN: 23180
- sysObjectID: not published in the sources checked
- sysDescr pattern: `sysDescrDBTM` `1.3.6.1.4.1.23180.2.1.1.1.1.1` is a textual description of the entity. A live sysDescr string was not published in the sources checked.
- Model OID: not defined as a dedicated model object in the objects checked
- Serial OID: `ip2AsiGeralSerialNumber` and `dvbs2AsiControlSerialNumber` are option-board serial objects. A chassis serial OID was not identified in this pass.
- Firmware OID: `sysManagementVersionDBTM` `1.3.6.1.4.1.23180.2.1.1.1.1.3`
- MAC OID: the MIB imports `MacAddress`. A chassis MAC OID was not identified in this pass.
- Other useful OIDs: station name `sysNameDBTM` `1.3.6.1.4.1.23180.2.1.1.1.1.2`; kernel version `sysKernelVersionDBTM`.
- SNMP versions: not restated from a manual in this pass
- Notes: The public DigitalTVRepo copy `TREDESS-DVBT-MIB.mib`, last updated 2014-07-11, passed `smilint -l 3`, compiled with pysmi, and `snmptranslate` resolved `sysDescrDBTM` and `sysManagementVersionDBTM`. Pull request #14 already adds `T/TRedess/TREDESS-DVBT-MIB.mib`, so this branch does not keep that file.
- Source: https://github.com/tyupiavto/DigitalTVRepo-RegionMonitoringWeb-/blob/master/TREDESS-DVBT-MIB.mib
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## ServiceNow use

Classify from PEN 23180. Prefer `TREDESS-FS-MIB` objects on Fourth Series units and `TREDESS-DVBT-MIB` objects on the earlier DVB-T tree. Use `sysManagementVersionDBTM` for management firmware on the earlier tree.
