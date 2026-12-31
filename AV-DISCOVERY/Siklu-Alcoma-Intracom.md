# Siklu, Alcoma, and Intracom

SNMP identification notes for ServiceNow Discovery.

## Siklu EtherHaul

- PEN: 31926, Siklu Communication LTD
- sysObjectID: a LibreNMS walk records `1.3.6.1.4.1.31926` and the module root `radioBridgeRoot`.
- sysDescr pattern: the same LibreNMS records show `EH-1200FX` and `EH-1200TL`.
- Model OID: LibreNMS uses sysDescr as the hardware string. A private model OID was not present in the stored `RADIO-BRIDGE-MIB` index.
- Serial OID: LibreNMS reads ENTITY-MIB `entPhysicalSerialNum.1`. A private serial object was not present in the stored index.
- Firmware OID: `rbSwBank1Version` `1.3.6.1.4.1.31926.1.5` and `rbSwBank2Version` `.1.6`. LibreNMS selects the bank whose running object equals `running`.
- MAC OID: not published in the sources checked
- Other useful OIDs: `rbSysTemperature` `1.3.6.1.4.1.31926.1.2`.
- SNMP versions: stored index includes `rbAgentSnmpVersion` with values v2c and v3.
- Notes: The Siklu module and OID index are already stored under `S/Siklu`.
- Source: OID/S/Siklu/OIDS.csv
- Source: https://github.com/librenms/librenms/issues/798
- Source: https://mibs.librenms.org/mib/siklu/RADIO-BRIDGE-MIB/

## Alcoma

- PEN: 12140, ALCOMA, Ltd
- sysObjectID: not published in the sources checked
- Model OID: not published as a single model string in the objects checked
- Serial OID: `alMPSerNumMW` `1.3.6.1.4.1.12140.2.3.11`. The stored MIB description says MW Serial Number.
- Firmware OID: `alMPVerSwMW` `1.3.6.1.4.1.12140.2.3.10`. The stored MIB description says MW Circuits version.
- Notes: `ALCOMA-MIB` and its OID index are already stored. The vendor page publishes separate MIB downloads by link series.
- Source: OID/A/Alcoma/OIDS.csv
- Source: https://www.alcoma.cz/mib-cacti-zabbix

## Intracom Telecom

- PEN: 1807, INTRACOM S.A.
- sysObjectID: BMC Discovery records OmniBAS-4P `1.3.6.1.4.1.1807.1.2.33`, StreetNode PTP `.1.2.41`, OmniBAS-8W `.1.2.30`, and WiBAS OSDR-HUB `.1.2.250`.
- Serial OID: not published in the sources checked
- SNMP versions: UltraLink GX80 datasheet lists SNMP v2c and v3.
- Notes: LibreNMS pull requests that added Intracom MIBs were closed without merge. No Intracom MIB directory is present in the current LibreNMS MIB tree, and no Intracom MIB file was retrieved in this pass. A public discussion records modem objects under `1.3.6.1.4.1.1807.55` and Ethernet statistics such as `1.3.6.1.4.1.1807.65.1.3.1.2.3`.
- Source: https://docs.helixops.ai/bin/IT-Operations-Management/Discovery/BMC-Discovery/Configipedia/What-you-can-discover/Supported-SNMP-devices/Intracom-Telecom/
- Source: https://intracom-telecom.com/downloads/pdf/products/wireless_access/UltraLink-GX80advanced_ds.pdf

## ServiceNow use

Use the recorded sysObjectID values for Siklu and the Intracom models BMC listed. For Alcoma MP radios, collect serial from `alMPSerNumMW` after a walk confirms `1.3.6.1.4.1.12140`.
