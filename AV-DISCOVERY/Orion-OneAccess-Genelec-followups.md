# Orion, OneAccess, Genelec, Neumann, QLab, ROE Visual, and Kinesys

SNMP identification notes for ServiceNow Discovery. Orion and OneAccess modules are already stored. Numeric OIDs are from the stored indexes. `snmptranslate` did not resolve the Orion or OneAccess instances because those stored modules have unlinked objects.

## Orion Networks

- PEN: 41970, Orion Networks International, Inc.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.41970.1.1.10.1.`.
- Model OID: `orionSystemSysModel` `1.3.6.1.4.1.41970.1.1.10.2.1.1.26`. LibreNMS reads instance `.0`.
- Serial OID: `orionSystemSerialno` `1.3.6.1.4.1.41970.1.1.10.2.1.1.24`. LibreNMS reads instance `.0`. The stored index types that object as a row.
- Firmware OID: `orionSystemSwVersion` `1.3.6.1.4.1.41970.1.1.10.2.1.1.2`. LibreNMS reads instance `.0` and strips the `Orion_OS` prefix.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/orionos.yaml
- Source: OID/O/Orion/OIDS.csv

## OneAccess

- PEN: 13191, OneAccess.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.13191.`.
- Model OID: `oacExpIMSysHwcProductName` column `1.3.6.1.4.1.13191.10.3.3.2.2.2.1.8`. LibreNMS reads instance `.0`.
- Serial OID: `oacExpIMSysHwcSerialNumber` column `1.3.6.1.4.1.13191.10.3.3.2.2.2.1.5`. LibreNMS reads instance `.0`.
- Firmware OID: `oacSysIMSysMainBSPVersion` `1.3.6.1.4.1.13191.10.3.3.2.1.5`. LibreNMS reads instance `.0`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/oneaccess.yaml
- Source: OID/O/OneAccess/OIDS.csv

## Genelec, Neumann, QLab, ROE Visual, and Kinesys

- Genelec Smart IP: Genelec documents a public REST API on port 80. Crestron and Q-SYS integrations read model, firmware, barcode, and MAC from that API. No Genelec SNMP MIB was found.
- Neumann KH DSP: Neumann documents Sennheiser Sound Control over TCP and IPv6, discovered by mDNS. No Neumann SNMP MIB was found.
- Figure 53 QLab: QLab 5 documents OSC on UDP 53000 and plain-text OSC on UDP 53535. No QLab SNMP MIB was found.
- ROE Visual: the processor sheet lists Art-Net, sACN, DMX, and REST. It does not list SNMP. ROE downloads require a login. NovaStar COEX controllers that can drive LED walls already have identification rows.
- Kinesys: K2 and Vector publish position data on UDP 6061. The Libra Pro operating manual checked in this pass does not mention SNMP. A third-party protocol index says Libra SNMP monitoring depends on configuration and does not publish OIDs. No Kinesys MIB was found.
- LiveU, DiGiCo, and Sound Devices recheck: the LU800 guide checked in this pass does not mention SNMP. DiGiCo S-Series and Quantum manuals checked do not mention SNMP. The Sound Devices 888 guide checked does not mention SNMP. Existing identification rows remain.
- Source: https://www.genelec.com/smart-ip-integration
- Source: https://www.neumann.com/en-us/products/monitors/kh-80-dsp-a-g
- Source: https://qlab.app/docs/v5/scripting/osc-dictionary-v5/
- Source: https://www.roevisual.com/uploads/files/Downloads/processor-mar-30-2021.pdf
- Source: https://kinesys.com/resources/

## ServiceNow use

Classify Orion on the sysObjectID prefix and read `orionSystemSerialno.0` after a walk confirms the instance. Classify OneAccess on prefix `1.3.6.1.4.1.13191.` and confirm the serial column instance on a walk. Use Genelec, Neumann, QLab, ROE, and Kinesys notes only as negative SNMP findings.
