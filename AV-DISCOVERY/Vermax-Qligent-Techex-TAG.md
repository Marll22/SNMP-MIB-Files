# Vermax, Qligent, Techex, TAG Video Systems, and Digital Alert Systems

SNMP identification notes for ServiceNow Discovery. Every statement below is taken from the cited source.

## Vermax EDFA, optical switch, and HFC optics

- PEN: no Vermax enterprise number was found in the IANA file checked. The published MIB packs use SCTE HMS modules under PEN 5591 and, for the LTP pack, NSCRTV modules under PEN 17409.
- sysObjectID: not published in the sources checked
- Serial, MAC, and firmware: the Vermax EDFA manual lists serial number, MAC address, and firmware version on the front-panel parameter display. It does not print the SNMP OIDs for those fields.
- SNMP versions: the manual says system status is monitored by SNMP and that two trap destinations can be set. It does not state v1, v2c, or v3.
- Notes: The public directory `https://snr.systems/site/data-files/Vermax/MIBs/Actual/` publishes `Vermax EDFA (1).zip`, `Vermax HL.zip`, `Vermax OS.zip`, and `Vermax LTP.zip`. The EDFA, HL, and OS packs contain SCTE HMS modules that are already stored in this repository, including `SCTE-HMS-HE-OPTICAL-AMPLIFIER-MIB` and `SCTE-HMS-HEADENDIDENT-MIB`. The LTP pack contains NSCRTV HFC modules that are already stored under `N/NSCRTV/`. The Vermax copies were not added as separate vendor files. The NSCRTV fiber-node copy failed `smilint -l 3`.
- Source: https://snr.systems/site/data-files/Vermax/MIBs/Actual/
- Source: https://snr.systems/site/data-files/Vermax/Manuals/Vermax_EDFA_MLP_v5.pdf

## Qligent Vision

- PEN: 43872, Q'ligent.inc
- Notes: The Vision product page lists OSS/BSS integration with SNMP v1, v2c, and v3, SNMP traps, and MIB. No public Qligent MIB file or numeric OID was found.
- Source: https://qligent.ru/products/vision/
- Source: https://oid-base.com/get/1.3.6.1.4.1.43872

## Techex tx edge and tx core

- PEN: not found in the IANA file checked
- Notes: Techex product pages and the DataMiner TXCore connector describe REST, WebSocket, Grafana, Splunk, and InfluxDB monitoring. Those sources do not document SNMP or a MIB.
- Source: https://techex.tv/products/tx-edge
- Source: https://docs.dataminer.services/connector/doc/Techex_MWCore.html

## TAG Video Systems

- PEN: 33699, TAG Video Systems
- SNMP versions: TAG monitoring pages say notifications can use SNMP v2 and v3 traps.
- Notes: DataMiner MCM-9000 documentation says the connector receives SNMP traps on port 162 and polls the device over HTTP. No public TAG MIB file was found.
- Source: https://www.tagvs.com/monitoring/thresholds-and-alarms
- Source: https://docs.dataminer.services/connector/doc/TAG_Video_Systems_MCM-9000.html

## Digital Alert Systems DASDEC

- PEN: 29044, Digital Alert Systems
- SNMP versions: the DataMiner DASDEC-III connector uses SNMP port 161.
- Default community: the same connector documents get community `public` and set community `private`.
- Notes: The connector notes say SNMP monitoring requires a proprietary SNMP package from Digital Alert Systems support. No public DASDEC MIB or numeric OID was found.
- Source: https://docs.dataminer.services/connector/doc/Digital_Alert_Systems_DASDEC-III_Technical.html

## ServiceNow use

Classify Vermax optics with SCTE HMS identity objects only after a walk confirms the device implements those standard modules. Do not add Qligent, TAG, or DASDEC SNMP System OID rows until a source publishes a sysObjectID.
