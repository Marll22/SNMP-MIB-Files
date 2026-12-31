# Icareus

SNMP identification notes for ServiceNow Discovery. Every OID below is taken from the cited source.

## Icareus Playout

- PEN: 39982, Icareus Ltd
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: `playoutDongleId` `1.3.6.1.4.1.39982.1.1.10` is a dongle identifier, not a chassis serial.
- Firmware OID: `playoutServerVersion` `1.3.6.1.4.1.39982.1.1.2`
- MAC OID: not published in the sources checked
- Other useful OIDs: `playoutServerStatus` `1.3.6.1.4.1.39982.1.1.1`; EIT, muxer, scheduler, and SIPSI status objects `.1.1.3` through `.1.1.7`; license objects `.1.1.8` through `.1.1.11`; traps `.1.1.21` through `.1.1.30`.
- SNMP versions: the monitoring page documents SNMP GET and traps on UDP 161 and 162. It does not name v1, v2c, or v3.
- Notes: The knowledge base prints the full `Playout-MIB` text and says the installed file is `/usr/share/snmp/mibs/Playout-MIB.txt`. The documented community is `icareus`. The printed MIB mixes SMIv1 imports with `NOTIFICATION-TYPE` and failed `smilint -l 3`, so the MIB file was not committed. The printed OIDs are indexed as web-documented rows in `OID/I/Icareus/OIDS.csv`.
- Source: https://helpdesk.icareus.com/portal/en/kb/articles/monitoring
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## ServiceNow use

Classify from PEN 39982 after a walk confirms `playoutServerVersion` or `playoutServerStatus`. Use community `icareus` only where the monitoring page configuration is in place.
