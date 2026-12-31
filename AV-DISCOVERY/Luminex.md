# Luminex

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources.

## GigaCore switches

- PEN: 56979 for Luminex Network Intelligence. Inventory objects in the Luminex KB are published under Broadcom PEN 4413.
- sysObjectID: not published in the sources checked
- sysDescr pattern: the KB example for GigaCore 20t shows `agentInventorySysDescription` `GigaCore20t, v1.5.1, Linux 5.4.2`
- Model OID: KB table lists `agentInventoryMachineModel` at `1.3.6.1.4.1.4413.1.1.1.1.1.4`
- Serial OID: KB table lists `agentInventorySerialNumber` at `1.3.6.1.4.1.4413.1.1.1.1.1.5`, example `LUM080PRO0016`
- Firmware OID: KB table lists `agentInventorySoftwareVersion` at `1.3.6.1.4.1.4413.1.1.1.1.1.13`
- MAC OID: KB table lists `agentInventoryBurnedInMacAddress` at `1.3.6.1.4.1.4413.1.1.1.1.1.9`
- Other useful OIDs: `rpsuStatus` `1.3.6.1.4.1.56979.2.1.1.1` with values 0 RPSU_OK, 1 RPSU_NOT_PRESENT, 2 RPSU_ACTIVE. CPU temperature `1.3.6.1.4.1.4413.1.1.43.1.8.1.5.1.0`.
- SNMP versions: SNMPv1 and SNMPv2c
- Notes: The KB says SNMP is disabled by default, the community `Public` cannot be changed, and access is read-only. The attached `LUMINEX-MIB-GC.txt` imports `LUMINEX-MIB`, which was not in the attachment list. The file also omits `OBJECT-TYPE` and `Integer32` imports and has no revision clause, so it failed `smilint -l 3` and was not committed. The attached `fastpath-mibs.zip` contains Broadcom Fastpath modules already represented under `B/Broadcom`. Confirm inventory OID numbering with a walk: the KB table and the Broadcom MIB object numbers differ by one. Luminex Software Inc. PEN 61704 is a different registration.
- Source: https://support.luminex.be/portal/en/kb/articles/gigacore-supported-snmp-oids

## LumiNode

- PEN: 56979 is the Luminex Network Intelligence registration. The published LumiNode walk does not use that tree.
- sysObjectID: the KB snmpwalk shows `1.3.6.1.4.1.8072.3.2.10`
- sysDescr pattern: `Linux luminode 5.4.3 #1 SMP PREEMPT Mon Oct 19 11:07:56 CEST 2020 armv7l`
- Notes: The KB lists standard MIB-II, SNMP, HOST-RESOURCES, and UCD-SNMP objects. Firmware notes say SNMP support arrived in LumiNode 2.2.0. Classify LumiNode with sysDescr, not with the generic net-snmp sysObjectID alone.
- Source: https://support.luminex.be/portal/en/kb/articles/luminode-snmp-mib-details
- Source: https://manuals.plus/m/ac9e174f4d8940f2fe2741e28111e9cbf083da58874734c82ee02bd9dbdb65f5

## ServiceNow use

Enable SNMP on GigaCore before Discovery. Use the Luminex KB inventory OIDs only after a walk confirms the instance numbering. Classify LumiNode with sysDescr.
