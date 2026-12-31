# Lawo

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources.

## Nova73 HD and mc2 HD core

- PEN: 14859 for Lawo AG. PEN 47720 is LAWO Informationssysteme GmbH.
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: DataMiner documents an SNMP connector for Lawo HD Core. No public Lawo MIB file was retrieved. Lawo download center access requires registration.
- SNMP versions: not published in the sources checked
- Notes: DataMiner connector defaults of community public/private are connector defaults, not confirmed Lawo factory defaults.
- Sources: https://docs.dataminer.services/connector/doc/Lawo_HD_Core.html ; https://docs.lawo.com/lawo-support-and-sla/lawo-support-download-software-and-components

## ServiceNow use

Confirm SNMP on the device before adding a classifier. Do not invent Lawo OIDs.
