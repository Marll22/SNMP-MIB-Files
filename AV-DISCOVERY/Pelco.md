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
- SNMP versions: not published in the sources checked
- Notes: Sarix SNMP Quick Start C5648M-A applies to Pelco IP cameras and encoders with firmware 1.6 or later. A public MIB file was not retrieved. A LibreNMS thread reports that a Sarix Pro IMP221-1IS walk did not include the 25066 tree, and the Pelco support note for that family lists standard MIB-II modules.
- Source: https://manuzoid.com/manuals/OpENQ-Pelco%20Sarix%20SNMP%20Quick%20Start%20Guide
- Source: https://community.librenms.org/t/new-device-pelco-ip-security-cams/18858

## ServiceNow use

Query the diagnostic OIDs above only after a walk shows the `1.3.6.1.4.1.25066` tree. Do not assume every Pelco camera implements that tree.
