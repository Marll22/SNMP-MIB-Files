# AtlasIED

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## GLOBALCOM / IED vACS supervision

- PEN: 24956, Innovative Electronic Designs, Inc. The IANA contact address is atlasied.com.
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: totalFaults 1.3.6.1.4.1.24956.2.2.2.1. Current fault table 1.3.6.1.4.1.24956.2.2.2.2. Clear trap .2.2.2.0.1 and fault trap .2.2.2.0.2.
- SNMP versions: not published in the sources checked
- Notes: The public IED.MIB text was retrieved from https://www.mtx.com/d/45977/IED.MIB. Direct curl received HTTP 403; the file text was recovered through a fetch of the same URL. The module passed smilint when RFC dependencies were available, compiled with pysmi, and snmptranslate resolved totalFaults. It is stored as `A/AtlasIED/IED-MIB.mib`. AtlasIED documentation says to load the IED MIB and query faults under 1.3.6.1.4.1.24956. That article names faultLoggerService and lastFault, which are not objects in the 2011 MIB file. GLOBALCOM controllers document SNMP on UDP/TCP 161 and 162.
- Source: https://www.mtx.com/d/45977/IED.MIB
- Source: https://www.atlasied.com/transportation-resources/article/203494787-system-supervision-using-snmp-for-monitoring-notification-of-fault-clear-conditions
- Source: https://www.atlasied.com/f/22648/AtlasIED_Network_Protocols-Ports.pdf

## IP-1522LR logic and relay module

- PEN: published OIDs are under 30586. IANA assigns 30586 to Xytronix Research & Design, Inc.
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: digital input 1 1.3.6.1.4.1.30586.62.4096, digital input 2 .62.4097, relay 1 .62.0.3.0, relay 2 .62.0.4.0.
- SNMP versions: quick start says select SNMP V1
- Notes: Out-of-box InformaCast setup uses agent port 161 and read/write community InformaCastM2M. Those community strings are the InformaCast integration values in the quick start, not a general factory default for every AtlasIED product.
- Source: https://www.atlasied.com/vcd/ATS007729-IP-1522LR-Quick-Start-Guide_RevC.pdf

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
