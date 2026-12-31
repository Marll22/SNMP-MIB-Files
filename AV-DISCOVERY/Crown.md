# Crown

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources.

## I-Tech and networked PIP amplifiers

- PEN: not recorded
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: Harman lists HiQnet TCP 3804 and Telnet 23 for I-Tech. The networked PIP manual says CobraNet variables can be monitored with SNMP software. No Crown amplifier MIB was found.
- SNMP versions: not published in the sources checked
- Notes: IQwic 8.01 release notes say SNMP support was added for PIP versions 2.00 and later. Third-party amplifier control is documented as HiQnet, which Harman says is not a public API.
- Sources: https://help.harmanpro.com/en_US/crown-network-ports ; https://www.crownaudio.com/en-US/softwares/iqwic-v8-01-windows

## ServiceNow use

Do not assume a Crown amplifier answers SNMP. CobraNet cards may answer the Peak Audio MIB already added.
