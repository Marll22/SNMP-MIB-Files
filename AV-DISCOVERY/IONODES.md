# IONODES

SNMP identification notes for ServiceNow Discovery. The MIB file was already stored under `I/IOnodes` before this search.

## ION series video encoders and decoders

- PEN: 40748, IONODES Inc.
- sysObjectID: LibreNMS detection matches `1.3.6.1.4.1.40748.1`
- Model OID: product registration nodes include `ionE100` `1.3.6.1.4.1.40748.1.3.1.1`, `ionE400` `.1.3.1.2`, `ionE100Mini` `.1.3.1.3`, `ionE100HD` `.1.3.1.4`, `ionR100` `.1.3.1.5`, and `tve110sd` `.1.3.1.6`. The stored MIB does not define a serial or firmware scalar.
- Serial OID: not defined in `IONODES-IONSERIES-MIB`
- Firmware OID: not defined in `IONODES-IONSERIES-MIB`
- Other useful OIDs: CPU usage `ionSysCpuUsage` `1.3.6.1.4.1.40748.2.1`, memory usage `ionSysMemUsage` `.2.2`, temperature `ionSysTemperature` `.2.3`, video input lock `ionVInAnalogSignalLock` `.3.2.1.3`
- SNMP versions: not restated in this pass
- Notes: Repository already stores `I/IOnodes/IONODES-IONSERIES-MIB.mib` and `OID/I/IOnodes/OIDS.csv`. This note records the LibreNMS discovery values. No MIB file was added.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/ionodes.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/ionodes.yaml
- Source: I/IOnodes/IONODES-IONSERIES-MIB.mib

## ServiceNow use

Classify on sysObjectID prefix `1.3.6.1.4.1.40748.1`. Use ENTITY-MIB or a live walk if a serial or firmware value is required, because the stored private MIB does not define those objects.
