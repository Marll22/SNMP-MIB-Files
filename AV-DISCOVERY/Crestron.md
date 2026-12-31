# Crestron

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## 3-Series and later control processors using Crestron enterprise MIBs

- PEN: 3212
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: CRESTRON-PRODUCTS-MIB says hrProcessorFrwID holds a product identity from that MIB. PRO2 is `1.3.6.1.4.1.3212.9.1`.
- Serial OID: not published in the sources checked. The stored CRESTRON-SYSTEM-MIB does not define a serial object. An OvrC feature request says processors expose a serial number over SNMP, but it does not publish the numeric OID.
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: crestronSysMIBVersion `1.3.6.1.4.1.3212.6.1.1`; crestronProgFilename `1.3.6.1.4.1.3212.7.2.3.2.4`; crestronProgState `.2.3.2.6`. Crestron docs list ROOT, SYSTEM, MONITOR, IO, and PROGRAM MIBs. Those modules are already in `C/Crestron/`. Crestron help says HOST-RESOURCES-MIB implements hrSystemUptime, hrSystemDate, hrMemorySize, hrStorageTable, and hrProcessorTable.
- SNMP versions: Crestron SNMP help documents the enterprise ID 3212. A public Zabbix template says the SNMP slot must be enabled on 3-Series processors and uses SNMPv2. BMC lists TSS-10 sysObjectID as the generic net-snmp value 1.3.6.1.4.1.8072.3.2.10, so sysObjectID alone is not a reliable Crestron classifier for that model.
- Notes: 4-Series SNMP configuration help says 4-Series, 3-Series, and 2-Series with CUZ 4.xxx support SNMP. GitHub code search for CRESTRON-SYSTEM-MIB found only this repository's copy.
- Source: https://help.crestron.com/toolbox/Content/System_Info/SNMP/snmp_mibs.html
- Source: https://help.crestron.com/toolbox/Content/System_Info/SNMP/SNMP_Configuration_4Series.htm
- Source: C/Crestron/CRESTRON-PRODUCTS-MIB.mib and CRESTRON-PROGRAM-MIB.mib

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

## DM NVX and DM NAX

- PEN: 3212
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: the security guide lists SNMP on UDP 161 and traps on UDP 162.
- SNMP versions: SNMPv2c and SNMPv3 on the documented DM NVX software release 5.2 or later.
- Notes: Managers are added with `snmpmanager` and access is set with `snmpaccess`. The guide does not publish a DM NVX sysObjectID.
- Source: https://www.crestron.com/getmedia/30a90f0f-e6d6-4fd5-b1ac-0ea83f13ba81/mg_sr_dm-nvx-systems

## AM-100 community defaults and 4-Series manager setup

- PEN: 3212
- Notes: The AM-100 operations guide says default SNMP settings are version 2c, Public Community `public`, and Private Community `private`. The 4-Series security reference guide says SNMP is enabled with `snmp enable`, and a manager must be added with a community name. `snmpallowall` defaults to off. The fetched 4-Series guide does not print a factory community named `public`.
- Source: https://www.crestron.com/getmedia/a3eb4d0e-f317-4a42-bdbc-a94b9226b0ed/mg_og_am-100_1
- Source: https://www.crestron.com/getmedia/092281be-65d9-40e8-983b-926a174c007a/mg_sr_4-series-control-systems

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.

## DM NVX snmpallowall default

- PEN: 3212
- Notes: Security guide Doc. 8560H says `snmpallowall` default is off. For SNMPv2 the community string is entered with `snmpmanager`. The fetched guide does not print a factory community named `public`.
- Source: https://www.crestron.com/getmedia/30a90f0f-e6d6-4fd5-b1ac-0ea83f13ba81/mg_sr_dm-nvx-systems
