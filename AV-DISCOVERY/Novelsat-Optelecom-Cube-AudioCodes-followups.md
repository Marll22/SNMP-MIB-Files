# Novelsat, Optelecom, Cube Optics, AudioCodes, and related follow-ups

SNMP identification notes for ServiceNow Discovery. The MIB modules and OID indexes named here are already stored.

## Novelsat

- PEN: 37576, NovelSat.
- Model OID: `nsCommonSystemHwConfigProductType` `1.3.6.1.4.1.37576.2.3.2.1`.
- Serial OID: `nsCommonSystemHwConfigSerialNumber` `1.3.6.1.4.1.37576.2.3.2.2`. Card serial column `nsCommonSystemHwConfigCardSerialNumber` `1.3.6.1.4.1.37576.2.3.2.6.1.3`.
- Firmware OID: `nsCommonSystemSwVersionFirmware` `1.3.6.1.4.1.37576.2.3.1.1`.
- MAC OID: `nsCommonSystemHwConfigMacAddress` `1.3.6.1.4.1.37576.2.3.2.4`.
- Other useful OIDs: demodulator branch `nsDemodulator` `1.3.6.1.4.1.37576.4`. MIB version `nsMibVersion` `1.3.6.1.4.1.37576.1`.
- sysObjectID: not published in the sources checked. Classify on PEN 37576 and confirm the product type object.
- Source: OID/N/Novelsat/OIDS.csv

## Optelecom

- PEN: 17534, Optelecom Inc.
- Model OID: `optcProductName` column `1.3.6.1.4.1.17534.2.2.1.1.1.4`.
- Serial OID: `optcSerialNumber` column `1.3.6.1.4.1.17534.2.2.1.1.1.6`.
- Firmware OID: `optcProductVersion` column `1.3.6.1.4.1.17534.2.2.1.1.1.7`.
- Source: OID/O/Optelecom/OIDS.csv

## HUBER+SUHNER Cube Optics

- PEN: 27894, Cube Optics AG.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.27894.10.1`.
- Serial OID: `cubominiSystemDataSerialNumber` `1.3.6.1.4.1.27894.11.241.1.1.1.1.2`. LibreNMS reads instance `.0`.
- Firmware OID: `cubominiSystemDataFwVersion` `1.3.6.1.4.1.27894.11.241.1.1.1.1.5`. LibreNMS reads instance `.0`.
- Model OID: LibreNMS hardware discovery uses `sysName.0`. Device name `cubominiSystemDataDeviceName` `1.3.6.1.4.1.27894.11.241.1.1.1.1.3`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/cubo.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/cubo.yaml

## AudioCodes

- PEN: 5003.
- Model OID: `acSysIdName` `1.3.6.1.4.1.5003.9.10.10.2.3.1`.
- Serial OID: `acSysIdSerialNumber` `1.3.6.1.4.1.5003.9.10.10.2.3.2`. Syntax is Unsigned32.
- Firmware OID: `acSysVersionSoftware` `1.3.6.1.4.1.5003.9.10.10.2.2.1`.
- Notes: AudioCodes gateways are used for broadcast and contribution voice. Modules are stored under `A/AudioCodes`.
- Source: OID/A/AudioCodes/OIDS.csv

## ATMedia

- PEN: 13458, ATMedia GmbH.
- Model OID: `acProductID` `1.3.6.1.4.1.13458.1.1.1`.
- Serial OID: `acSerialNumber` `1.3.6.1.4.1.13458.1.1.2`.
- Firmware OID: `acSoftVersion` `1.3.6.1.4.1.13458.1.2.1`.
- Source: OID/A/Atmedia/OIDS.csv

## Terawave

- PEN: 4513.
- Model OID: `teraNEModel` `1.3.6.1.4.1.4513.5.3.3.1.3`.
- Serial OID: installed unit serial column `teraInstallUnitSerial` `1.3.6.1.4.1.4513.5.3.1.1.8`. Card serial column `teraCardMfgSerial` `1.3.6.1.4.1.4513.17.1.3`. Both are INTEGER.
- Firmware OID: card software version column `teraCardMfgSWVersion` `1.3.6.1.4.1.4513.17.1.4`. Syntax is INTEGER.
- Source: OID/T/Terawave/OIDS.csv

## Wowza Streaming Engine

- PEN: 46706, Wowza Media Systems, LLC.
- Firmware OID: `serverCounterGetVersion` column `1.3.6.1.4.1.46706.100.10.1.1.1.28`.
- Serial OID: not defined in the stored index.
- Source: OID/W/Wowza Media Systems/OIDS.csv

## Tranzeo

- PEN: the stored MIB uses `1.3.6.1.4.1.24350`. IANA lists 24350 as Sensoria Corporation.
- Firmware OID: `versionFirmware` `1.3.6.1.4.1.24350.1.2`. Release `versionRelease` `1.3.6.1.4.1.24350.1.7`.
- Source: OID/T/Tranzeo Wireless/OIDS.csv

## West Mountain Radio

- PEN: the stored MIB uses `1.3.6.1.4.1.15117`. IANA lists 15117 as Protection One Inc.
- Model OID: `name` `1.3.6.1.4.1.15117.1.1.1`.
- Firmware OID: `version` `1.3.6.1.4.1.15117.1.1.2`.
- Source: OID/W/West Mountain Radio/OIDS.csv

## Tektronix WFM and WVR

- PEN: 128.
- Firmware OID: `swVersion` `1.3.6.1.4.1.128.5.2.10.1.3`.
- MAC OID: the WFM/WVR/AMM MIB reference lists `macAddress` as `{ gen 10 }`, numeric `1.3.6.1.4.1.128.5.2.10.1.10`.
- Other useful OIDs: `fpgaVersions` `1.3.6.1.4.1.128.5.2.10.1.4`. Instrument name `instId` `1.3.6.1.4.1.128.5.2.10.1.6`. Waveform mode table is under `wfm` `{ wfm-mon 5 }`.
- Notes: The public MIB file was still not retrieved. The numeric OIDs above come from the published MIB reference tables. WardWitt/TekRemote controls these instruments over SNMP and does not publish a MIB file.
- Source: https://download.tek.com/manual/077007804web.pdf
- Source: https://github.com/WardWitt/TekRemote

## ServiceNow use

Classify Novelsat on PEN 37576 and read product type, serial, and firmware. Classify Cube Optics on `1.3.6.1.4.1.27894.10.1`. Classify Optelecom, ATMedia, Terawave, AudioCodes, and Wowza from their private identity objects. For Tektronix waveform monitors, read `swVersion` and `macAddress` after SNMP is enabled.
