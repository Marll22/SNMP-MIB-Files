# SpinetiX

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited source.

## HMP, DiVA, iBX, and DSOS players

- PEN: 29888
- sysObjectID: See OID/S/SpinetiX/OIDS.csv for per-model sysObjectID values
- sysDescr pattern: SpinetiX <model>, and from DSOS 5.0.0 also the DSOS version
- Model OID: not published in the sources checked
- Serial OID: 1.3.6.1.4.1.29888.3.1.2.0 on DSOS 5.0.0 and later
- Firmware OID: 1.3.6.1.4.1.29888.3.1.1.0 on DSOS 5.0.0 and later
- MAC OID: not published in the sources checked
- Other useful OIDs: sysName is the hostname. SNMP is read-only and sends no traps.
- SNMP versions: SNMPv2c
- Notes: SNMP access is closed by default. Network settings document the default read-only community as public. The SpinetiX MIB files were not found as a standalone download, and firmware redistribution is not permitted by the download site notice.
- Source: https://support.spinetix.com/wiki/SNMP_monitoring
