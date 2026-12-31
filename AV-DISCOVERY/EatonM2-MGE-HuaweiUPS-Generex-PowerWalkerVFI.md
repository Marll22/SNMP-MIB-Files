# Eaton UPS M2, MGE PDU, Huawei UPS, Generex, PowerWalker VFI, and Marathon UPS

SNMP identification notes for ServiceNow Discovery. Eaton XUPS objects are already stored. These notes add the remaining LibreNMS power classifiers used on AV racks.

## Eaton UPS M2

- PEN: 534, Eaton Corporation.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.534.1` and excludes sysDescr starting `ConnectUPS Web/SNMP Card`.
- Model OID: `xupsIdentModel` `1.3.6.1.4.1.534.1.1.2`. LibreNMS reads instance `.0`.
- Serial OID: `xupsIdentSerialNumber` `1.3.6.1.4.1.534.1.1.6`. LibreNMS reads instance `.0`.
- Firmware OID: `xupsIdentSoftwareVersion` `1.3.6.1.4.1.534.1.1.3`. LibreNMS reads instance `.0`.
- Notes: the earlier Eaton UPS row covers ConnectUPS cards. This rule covers the other `1.3.6.1.4.1.534.1` agents.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/eatonupsm2.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/eatonupsm2.yaml

## Eaton MGE PDU

- PEN: 705. IANA lists 705 as Merlin Gerin. LibreNMS labels the OS Eaton MGE PDU.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.705.2`.
- Serial OID: the Eaton index records `upsmgIdentSerialNumber` `1.3.6.1.4.1.705.1.1.7` on `MG-SNMP-UPS-MIB`. That object is under `.705.1`, not the PDU sysObjectID `.705.2`.
- Notes: the local LibreNMS copy has an MGE PDU detection file and no discovery file. Confirm identity objects with a walk.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/mgepdu.yaml
- Source: OID/E/Eaton/OIDS.csv

## Huawei UPS

- Classification: LibreNMS matches sysDescr `Linux GSE200M` or `UPS` when UPS-MIB `upsIdentManufacturer.0` is `HUAWEI`.
- Model OID: UPS-MIB `upsIdentModel.0` `1.3.6.1.2.1.33.1.1.2.0`.
- Firmware OID: UPS-MIB `upsIdentUPSSoftwareVersion.0` `1.3.6.1.2.1.33.1.1.3.0`.
- Serial OID: LibreNMS Huawei UPS discovery does not name a serial object. Probe UPS-MIB and ENTITY-MIB serial objects.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/huaweiups.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/huaweiups.yaml

## Generex UPS adapter

- Classification: LibreNMS matches sysObjectID `1.3.6.1.2.1.33` with sysDescr matching `SNMP Agent`, `CS121`, or `CS141`.
- Model OID: LibreNMS reads UPS-MIB `upsIdentManufacturer.0` and `upsIdentModel.0`.
- Firmware OID: LibreNMS reads `upsIdentAgentSoftwareVersion.0` and also parses sysDescr with `/^(?<hardware>\w+) v (?<version>[\d.]+$)/`.
- Notes: Generex adapters front many UPS brands. Classify on the UPS-MIB sysObjectID plus the adapter sysDescr, not on a private enterprise number.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/generex-ups.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/generex-ups.yaml

## PowerWalker VFI

- Classification: LibreNMS matches sysObjectID `1.3.6.1.4.1.3808.1.1.1` with sysDescr `Power Management Card`, or net-snmp sysObjectID `1.3.6.1.4.1.8072.3.2.10` with sysDescr `Linux SNMP-System` when UPS-MIB software version is present.
- Model OID: UPS-MIB `upsIdentModel.0`.
- Firmware OID: UPS-MIB `upsIdentUPSSoftwareVersion.0`.
- Notes: PEN 3808 is CyberPower. The PowerWalker VFI rule uses the CyberPower UPS sysObjectID together with sysDescr `Power Management Card`. The CyberPower rule excludes that sysDescr.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/powerwalker-vfi.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/powerwalker-vfi.yaml

## Marathon UPS

- sysObjectID: LibreNMS matches `1.3.6.1.4.1.2021.1.1.1`. IANA lists 2021 as U.C. Davis. That value is not a Marathon private enterprise number.
- Notes: the local LibreNMS copy has a detection file and no discovery file. Do not classify Marathon on PEN 2021 alone without the full sysObjectID.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/marathonups.yaml

## ServiceNow use

Classify Eaton M2 UPS on `1.3.6.1.4.1.534.1` when sysDescr is not a ConnectUPS card, then read `xupsIdentSerialNumber.0`. Classify MGE PDU on `1.3.6.1.4.1.705.2`. Classify Huawei UPS from sysDescr plus UPS-MIB manufacturer `HUAWEI`. Classify Generex from UPS-MIB sysObjectID plus CS121 or CS141 sysDescr. Classify PowerWalker VFI on the CyberPower UPS sysObjectID only when sysDescr is `Power Management Card`.
