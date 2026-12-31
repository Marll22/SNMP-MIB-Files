# ZeeVee

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited source.

## ZyPer Management Platform

- PEN: 53995
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: zvzServerInfoVersion
- Serial OID: zvzServerInfoSerialNumber zvzServerInfoHostname
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: Manual walk shows hostname, version, serial, uptime, license, and device counts. Numeric OIDs are in Z/ZeeVee/ZEEVEE-MIB.mib.
- SNMP versions: SNMPv2c and SNMPv3
- Notes: Manual example creates a v2c community named public. That is an example, not stated as a factory default. SNMPv3 accounts are MD5, no encryption, read-only.
- Source: https://www.zeevee.com/zeevee-mib/
