# AudioScience, AETA Audio, and Qualis Audio

SNMP identification notes for ServiceNow Discovery. Every OID below is taken from the cited source or from the committed MIB.

## AudioScience ASI2816

- PEN: 58172
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published as a dedicated model object. Module part number column is `asi2816ModulePartNumber`.
- Serial OID: device `serialNumber` `1.3.6.1.4.1.58172.24.1.1.4`. Module serial column `asi2816ModuleSerial` `1.3.6.1.4.1.58172.24.2.2816.1.2.1.4`.
- Firmware OID: `firmwareVersion` `1.3.6.1.4.1.58172.24.1.2.3`
- MAC OID: not published in the sources checked
- Other useful OIDs: `asi2816ModulesCount` `1.3.6.1.4.1.58172.24.2.2816.1.1`. Tuner RSSI, SNR, frequency, and silence detection are in the ASI2816 MIB.
- SNMP versions: the product page says SNMP support for network monitoring. It does not name v1/v2c/v3 separately.
- Notes: Official zip `https://www.audioscience.com/internet/download/firmware/asi2800/ASI2816-MIBs-0.10.0.zip` contains `AUDIOSCIENCE-SNMP-MIB`, `AUDIOSCIENCE-DEVICESPECIFIC-MIB`, `AUDIOSCIENCE-DEVICEINFO-MIB`, and `AUDIOSCIENCE-ASI2816-MIB`. All four passed `smilint -l 3`, compiled with pysmi, and `snmptranslate` resolved `serialNumber` and `asi2816ModuleSerial`. Files are stored under `A/AudioScience/`.
- Source: https://www.audioscience.com/internet/products/tuner_audio/asi2816.htm
- Source: https://www.audioscience.com/internet/download/firmware/asi2800/ASI2816-MIBs-0.10.0.zip
- Source: https://www.audioscience.com/internet/products/tuner_audio/datasheet_ASI2816.pdf

## AETA Audio MultiScoop and ScoopTeam

- PEN: 29393, AETA AUDIO SYSTEMS
- Notes: The MultiScoop product page lists SNMP for supervision of all codecs. The DataMiner connector polls SNMP on port 161X, where X is the codec card slot, and uses connector defaults public and private. Those community values are connector defaults, not confirmed factory defaults. The connector documents system name, firmware version, codec status, and alarms. Numeric OIDs and a public MIB file were not published in the sources checked.
- Source: https://www.aeta-audio.com/en/products/multiscoop-2/
- Source: https://docs.dataminer.services/connector/doc/AETA_AUDIO_SYSTEMS_MultiScoop_AES67.html

## Qualis Audio Sentinel

- PEN: 39318, QUALIS AUDIO, INC.
- Notes: Sentinel firmware 1.30 added SNMP alarm status and notifications. Community names for reads and notifications are configurable. The downloads page publishes the user manual and release notes. A public MIB file was not listed on the downloads page checked.
- Source: https://manualzilla.com/doc/5759808/sentinel-release-notes
- Source: http://www.qualisaudio.com/downloads.htm

## ServiceNow use

Classify ASI2816 tuners from PEN 58172 together with `serialNumber` and `firmwareVersion`. For AETA and Qualis, record the SNMP behavior and do not invent OIDs that the sources did not print.
