# Microwave Networks and remaining satcom registrants

SNMP identification notes for ServiceNow Discovery.

## Microwave Networks Incorporated

- PEN: 3323
- sysObjectID: LibreNMS detection matches prefix `1.3.6.1.4.1.3323.11.1`. Published registration nodes are `mnRegSysProtAMT` `1.3.6.1.4.1.3323.11.1.1`, `mnRegSysProtAMTL` `.11.1.2`, `mnRegSysProtAMTM` `.11.1.3`, `mnRegSysProtMX` `.11.1.4`, and `mnRegSysProtMXD` `.11.1.5`.
- Serial OID: `mnPrInventSerialText` `1.3.6.1.4.1.3323.13.1.6.1.1.7`
- Firmware OID: `mnPrInventVersionText` `1.3.6.1.4.1.3323.13.1.6.1.1.5`
- Model OID: `mnPrInventCompText` `1.3.6.1.4.1.3323.13.1.6.1.1.2` and part number `mnPrInventModPartText` `.1.1.3`
- Other useful OIDs: RFU temperature `mnPrPerfBaseRFUTemp` `1.3.6.1.4.1.3323.13.1.4.1.1.20`
- Notes: `OID/M/MNI/OIDS.csv` already indexes `MNI-PROTEUS-AMT-MIB`. The public LibreNMS copy header says `Do not distribute without Microwave Networks Incorporated approval.` The MIB file was not committed. Inventory columns are indexed already.
- Source: OID/M/MNI/OIDS.csv
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/mni.yaml
- Source: https://mibs.librenms.org/mib/mni/MNI-PROTEUS-AMT-MIB/

## S3 Satcom

- PEN: 37709
- Notes: dB Broadcast acquired the S3 Satcom portfolio in 2022. The SatService S3Satcom-ACU driver uses the Tadiran-Scopus serial protocol. The driver page says the default TCP port is 2008 and does not document SNMP. No public S3 MIB was found.
- Source: https://satservicegmbh.de/files/satnms/doc/MNC/manual/device-driver-descriptions-s3satcom-acu.html
- Source: https://dbbroadcast.co.uk/db-broadcast-aquires-satcom-portfolio/

## EUROCOM, Global SATCOM Technology, California Microwave, STB Broadcast, Enfo Broadcast, Satcom Technologies EMC, and Microwave Bypass Systems

- EUROCOM Satellite Systems AS PEN 29870. No public MIB or product OID found.
- Global SATCOM Technology PEN 38475. Company profile describes satellite ground terminals. No public MIB or product OID found.
- California Microwave PEN 525. No public MIB or product OID found.
- STB Broadcast PEN 35869. No public MIB or product OID found.
- Enfo Broadcast AS PEN 31087. No public MIB or product OID found.
- Satcom Technologies EMC PEN 34820. No public MIB or product OID found.
- Microwave Bypass Systems PEN 221. No public MIB or product OID found.
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## ServiceNow use

Classify Microwave Networks radios on sysObjectID prefix `1.3.6.1.4.1.3323.11.1`. Read serial and version from the inventory table after confirming the component index. Do not treat the S3 Satcom ACU serial driver as an SNMP agent.
