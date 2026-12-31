# Qube Cinema

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## XP-D and related cinema servers

- PEN: not confirmed in this pass. IANA lists Qube Technologies Sp. z o.o. at 35630, which is not confirmed as Qube Cinema.
- Notes: A 2009 report says Qube service partners used SNMP remote monitoring. The cinema-nmap project identifies XP-D servers with a read-only SOAP identity API on TCP 8080, not SNMP. No public Qube Cinema MIB or numeric OID was found.
- Source: https://businessofcinema.com/international-news/qube-cinema-strong-to-expand-service-network-in-us/27591
- Source: https://github.com/jamiegau/cinema-nmap-scripts

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
