# Crestron

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## 3-Series and later control processors using Crestron enterprise MIBs

- PEN: 3212
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: crestronSysMIBVersion 1.3.6.1.4.1.3212.6.1.1. Crestron docs list ROOT, SYSTEM, MONITOR, IO, and PROGRAM MIBs.
- Other useful OIDs: none recorded
- SNMP versions: Crestron SNMP help documents the enterprise ID 3212. A public Zabbix template says the SNMP slot must be enabled on 3-Series processors and uses SNMPv2. BMC lists TSS-10 sysObjectID as the generic net-snmp value 1.3.6.1.4.1.8072.3.2.10, so sysObjectID alone is not a reliable Crestron classifier for that model.
- Notes: https://help.crestron.com/toolbox/Content/System_Info/SNMP/snmp_mibs.html
- Source: None

## AM-100 AirMedia

- PEN: 3212
- sysObjectID: not published in the sources checked
- sysDescr pattern: 1.3.6.1.4.1.3212.100.3.2.1.1.0
- Model OID: 1.3.6.1.4.1.3212.100.3.2.1.2.0
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: Projection status 1.3.6.1.4.1.3212.100.3.2.7.1.0; current source 1.3.6.1.4.1.3212.100.3.2.6.2.0.
- Other useful OIDs: none recorded
- SNMP versions: From the public PRTG/APC DDF crestron_airmedia.xml. The DDF labels the device Crestron AM-100.
- Notes: https://github.com/TechBjumper/ddfs/blob/main/crestron_airmedia.xml
- Source: None

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
