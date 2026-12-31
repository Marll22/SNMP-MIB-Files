# VIVOTEK

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## Network cameras

- PEN: 23465
- sysObjectID: LibreNMS test data records `1.3.6.1.4.1.23465`
- sysDescr pattern: LibreNMS test data records `Mega-Pixel Network Camera`
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: LibreNMS test data shows IF-MIB `ifPhysAddress` on the Ethernet interface
- Other useful OIDs: VIVOTEK support says cameras follow RFC1213 MIB-II
- SNMP versions: not published in the sources checked
- Notes: The support article says the camera MIB file is RFC1213-MIB, available from `ftp://fae:fae@ftp.vivotek.com/Tool/RFC1213-MIB.mib`. That file is the standard MIB-II module, not a VIVOTEK private MIB. No private camera MIB was published in the support article checked.
- Source: https://vivotek.zendesk.com/hc/en-001/articles/13324715820313--All-cameras-What-are-VIVOTEK-s-MIB-module-definitions
- Source: https://vivotek.zendesk.com/hc/en-001/articles/13325004614425--All-cameras-Where-can-I-download-the-MIB-file-for-SNMP-communication
- Source: https://github.com/librenms/librenms/blob/master/tests/snmpsim/vivotek.snmprec

## ServiceNow use

Classify with sysObjectID `1.3.6.1.4.1.23465` and sysDescr `Mega-Pixel Network Camera` after a walk confirms those values. Use standard MIB-II objects for name and MAC.

## IB8156-C and IB8168-C

- PEN: 23465
- Notes: The camera manual lists SNMP v2 and v3 disabled by default. rocommunity default is `Public`. rwcommunity default is `Private`. SNMPv3 secnamero default is `Public` and secnamerw default is `Private`. A manual-site page labeled Vivitek IB8156-C is this VIVOTEK camera manual.
- Source: https://www.kamery-ip.com/zalacznik/Instrukcja-obslugi-Vivotek-IB8168-3469.pdf
