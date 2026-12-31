# HUBER+SUHNER BKtel

SNMP identification notes for ServiceNow Discovery. The MIB files were already stored under `B/BKTEL` before this search.

## HFC-862 optical amplifiers and network elements

- PEN: 7501, HUBER+SUHNER BKtel GmbH (HFC)
- sysObjectID: LibreNMS detection matches `1.3.6.1.4.1.7501.1.2.100` and `1.3.6.1.4.1.7501.1.2.99`. The LibreNMS test recording `bktel-oa_koa` reports sysObjectID `1.3.6.1.4.1.7501.1.2.100`.
- sysDescr pattern: the same recording reports `Net Element Controller for HFC Cable TV components`
- Model OID: `neModuleModelName` `1.3.6.1.4.1.7501.1.1.1.16.1.3`. LibreNMS reads the model from instance `.49` of that column.
- Serial OID: `neModuleSerialNumber` `1.3.6.1.4.1.7501.1.1.1.16.1.12`
- Firmware OID: `neceCommonFirmwareId` `1.3.6.1.4.1.7501.1.2.100.1.2.1.4`
- Other useful OIDs: `neType` `1.3.6.1.4.1.7501.1.1.1.1`. Optical amplifier temperature and power objects are in `BKTEL-HFC862-OA-V01-MIB`.
- SNMP versions: not restated in this pass
- Notes: Repository already stores the six BKTEL-HFC862 modules and `OID/B/BKTEL/OIDS.csv`. This note records the LibreNMS discovery values. No MIB file was added.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/bktel-oa.yaml
- Source: https://github.com/librenms/librenms/blob/master/tests/snmpsim/bktel-oa_koa.snmprec
- Source: B/BKTEL/BKTEL-HFC862-HMSNE-MIB.mib

## ServiceNow use

Classify on sysObjectID prefix `1.3.6.1.4.1.7501`. Use the module table for model and serial after confirming the chassis index. The LibreNMS recording uses module index 49.
