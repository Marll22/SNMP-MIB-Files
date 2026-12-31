# Broadcast Tools

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources.

## Site Sentinel 16

- PEN: 20839
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: `meterValue` `1.3.6.1.4.1.20839.1.2.1.1.1.2`. The committed MIB also defines temperature, status, and relay tables.
- SNMP versions: the Site Sentinel 16 G2 manual lists SNMP among the supported protocols.
- Notes: The G2 manual says SNMP is enabled by default, traps go to UDP 162, and a cold-start trap is sent at boot when traps are enabled. DataMiner documents default communities public and private. The public MIB copy at http://www3.nautel.com/pub/SNMP_MIBs/SiteSentinel16.mib passed `smilint -l 3`, pysmi, and snmptranslate and was stored as `B/Broadcast Tools/BTI-SITESENTINEL16-MIB.mib`. The newer G2 zip from Broadcast Tools uses the same module name but failed `smilint` because of mixed SMIv1/SMIv2 constructs and the type name `GUAGE32`, so that file was not committed.
- Source: http://www3.nautel.com/pub/SNMP_MIBs/SiteSentinel16.mib
- Source: https://broadcasttools.com/wp-content/uploads/2026/09/Manual_SiteSent16-G2.pdf
- Source: https://docs.dataminer.services/connector/doc/Broadcast_Tools_Site_Sentinel_Technical.html

## ServiceNow use

Classify Site Sentinel units with PEN 20839 and the meter and temperature columns after a walk confirms those tables.
