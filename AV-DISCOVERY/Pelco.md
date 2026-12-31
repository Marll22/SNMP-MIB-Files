# Pelco

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## Sarix cameras and encoders

- PEN: 25066
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: `1.3.6.1.4.1.25066.1.1.2` (`ModelName`). Model number is `.1.1.1`.
- Serial OID: `1.3.6.1.4.1.25066.1.1.3`
- Firmware OID: `1.3.6.1.4.1.25066.1.1.4`. Software version is `.1.1.5`.
- MAC OID: not published in the sources checked
- Other useful OIDs: system temperature `.1.1.7`; power status `.1.1.8`; voltage status `.1.1.9`; alarm table `.1.3.1`; relay table `.1.3.2`. Full list is in `OID/P/Pelco/OIDS.csv`.
- SNMP versions: current Sarix manuals document SNMP v2c and v3. The manuals say SNMP is enabled on the camera SNMP page.
- Notes: Sarix SNMP Quick Start C5648M-A applies to Pelco IP cameras and encoders with firmware 1.6 or later. A public camera MIB file was not retrieved. Current manuals say the MIB is on www.pelco.com/updates. A LibreNMS thread reports that a Sarix Pro IMP221-1IS walk did not include the 25066 tree, and the Pelco support note for that family lists standard MIB-II modules. Sarix Corner Series 3 firmware 5.30.0.24 release notes say improved MIB OIDs include manufacturer name, model number, serial number, and version.
- Source: https://manuzoid.com/manuals/OpENQ-Pelco%20Sarix%20SNMP%20Quick%20Start%20Guide
- Source: https://community.librenms.org/t/new-device-pelco-ip-security-cams/18858
- Source: https://www.pelco.com/fs/documents/pelco-standard-fixed-camera-operations-manual-en.pdf
- Source: https://www.pelco.com/fs/documents/Sarix-Corner-Camera-3-Series-Firmware-Release-Notes-v5.34.0.86.pdf

## VideoXpert VxSNMP agent

- PEN: 25066
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: `1.3.6.1.4.1.25066.10.1.1.1.2` (`vxSysDescriptionModelNumber`). Product name is `.10.1.1.1.1`.
- Serial OID: `1.3.6.1.4.1.25066.10.1.1.1.3` (`vxSysDescriptionSerialNumber`)
- Firmware OID: component version column `1.3.6.1.4.1.25066.10.1.2.1.1.3` (`vxComponentVersion`)
- MAC OID: not published in the sources checked
- Other useful OIDs: device model column `1.3.6.1.4.1.25066.10.1.3.2.1.4`; device name `.1.3.2.1.3`; device state `.1.3.2.1.6`; hard-drive temperature `.10.1.1.2.1.1.3`.
- SNMP versions: the quick start guide documents SNMPv3. The shipped `snmpd.conf` sets `rouser VxSnmpUser priv`.
- Notes: `PELCO-VIDEOXPERT-MIB` revision 2017-09-06 was extracted from the public VxSNMP Agent v3.0 installer. The module passed `smilint -l 3`, mibdump, and `snmptranslate`. The agent monitors a VideoXpert system, including camera name, model, and state. VideoXpert Enterprise is marked discontinued on the Pelco product page. The installer page says a VX-SNMP license is required after a 90-day trial.
- Source: https://www.pelco.com/fs/documents/VideoXpert-VxSNMP-Agent-v3.0-1.exe
- Source: https://www.pelco.com/fs/documents/C6608M-B_VxSNMPAgent_v1.1_QuickStartGuide_rebranded.pdf
- Source: P/Pelco/PELCO-VIDEOXPERT-MIB.mib

## Spectra Enhanced PTZ

- PEN: 25066
- sysObjectID: not published in the sources checked
- Model OID: not printed in the Spectra Enhanced sources checked
- Serial OID: not printed in the Spectra Enhanced sources checked
- Firmware OID: not printed in the Spectra Enhanced sources checked
- Notes: Firmware release 5.34.0.42 says improved MIB OIDs include manufacturer name, model number, serial number, and version number, and does not print the numeric OIDs. The operations manual documents SNMP v2c and v3 and says the MIB is on www.pelco.com/updates. That page did not return a MIB file in this pass. IANA 63980 is Pelco Solutions and was not used here.
- Source: https://www.pelco.com/fs/documents/Spectra-Enhanced-8-PTZ-Firmware-Release-Notes-v5.42.0.44.pdf
- Source: https://www.pelco.com/fs/documents/pelco-spectra-enhanced-ptz-and-spectra-pro-ptz-operations-manual-en.pdf

## ServiceNow use

Query the Sarix diagnostic OIDs only after a walk shows the `1.3.6.1.4.1.25066.1` tree. Query Spectra Enhanced identity objects only after a walk shows which tree that firmware implements. Query the VideoXpert objects only after a walk shows `1.3.6.1.4.1.25066.10`. Do not assume every Pelco camera implements the Sarix tree.
