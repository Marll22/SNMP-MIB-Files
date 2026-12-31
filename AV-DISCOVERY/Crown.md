# Crown

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources.

## I-Tech and networked PIP amplifiers

- PEN: 4326 (`Crown International`)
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

## DSi 2.0

- Notes: Crown product pages say every DSi 2.0 amplifier has SNMP for theater-management and cinema NOC systems. The public MIB is the JBL DSi2 module under Harman enterprise 47645, documented in `AV-DISCOVERY/JBL-DSi.md`. Crown DCi network amplifiers use HiQnet, Telnet, and TFTP. Harman port lists for DCi do not include SNMP.
- Source: https://www.crownaudio.com/en-US/products/dsi-2-0-series
- Source: https://help.harmanpro.com/en_US/general-dci-drivecore-inquiries/crown-network-ports

## ServiceNow use

Do not assume a Crown amplifier answers SNMP. CobraNet cards may answer the Peak Audio MIB already added. For DSi 2.0, use the JBL DSi2 serial and firmware OIDs after a walk confirms enterprise 47645.