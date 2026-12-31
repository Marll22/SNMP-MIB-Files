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
- Other useful OIDs: sysName is the hostname. SNMP is read-only and sends no traps. DSOS 5.0.0 and later also publish dsosServiceSerialNumber 1.3.6.1.4.1.29888.3.1.3.0, dsosMode .3.1.4.0, dsosBootCounter .3.1.5.0, dsosBootCounterResetDelay .3.1.6.0, and dsosBootCounterVolatile .3.1.7.0. Per-model sysObjectID values are in OID/S/SpinetiX/OIDS.csv, including HMP400 1.3.6.1.4.1.29888.1.8 and iBX440 .1.11.
- SNMP versions: SNMPv2c
- Notes: SNMP access is closed by default. Network settings document the default read-only community as public. The SpinetiX MIB files were not found as a standalone download, and firmware redistribution is not permitted by the download site notice.
- Source: https://support.spinetix.com/wiki/SNMP_monitoring
