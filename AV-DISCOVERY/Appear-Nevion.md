# Appear and Nevion

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## Appear TV

- PEN: 23916
- sysObjectID: a Check_MK plugin classifies devices whose sysObjectID starts with 1.3.6.1.4.1.23916
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: alarm table 1.3.6.1.4.1.23916.3.1.4.1. msgText is column 4. msgSeverity is column 13.
- SNMP versions: a SolarWinds user reported that SNMPv1 with community public returned alarm text, while SNMPv2c returned no such instance for the same walk. That is a user report.
- Notes: Centreon documents an Appear TV SNMP connector and uses community public as the plugin default example. No Appear MIB file was found.
- Source: https://github.com/mbirth/check_mk-plugins
- Source: https://thwack.solarwinds.com/discussion/83205/appeartv-device-monitoring
- Source: https://docs.centreon.com/pp/integrations/plugin-packs/procedures/hardware-devices-video-appeartv-snmp/

## Nevion

- PEN: 8768, formerly Network Electronics, and 13130, Nevion AS
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: the Multicon SNMP data model manual names NWORK-MIB and the object moduleAlarmCount. It does not print the numeric enterprise root in the excerpts checked.
- SNMP versions: not published in the sources checked
- Notes: No public NWORK-MIB file was found.
- Source: https://www.manualsdir.com/manuals/782182/nevion-multicon-snmp.html

## Virtuoso

- PEN: 8768 and 13130
- Notes: The Virtuoso user manual revision 2.8.30 lists an SNMPv2c agent and configurable read and write communities. It does not print factory defaults or numeric OIDs. The front panel shows the serial number. Pull request #14 already updates Nevion MIB and OID files, so this branch does not change those files.
- Source: https://sc-journal.com/view/1414491/nevion-virtuoso-operation-user-s-manual-262/

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.

## Multicon tree printed by the data model manual

- PEN: 8768
- Other useful OIDs: the Multicon SNMP data model manual prints the supported tree as `1.3.6.1.4.1.8768.1.4`. It names `moduleAlarmCount` and `crosspointInputNum` and does not print their numeric OIDs. The generic log tree is printed as `1.3.6.1.4.1.8768.4`.
- SNMP versions: the Multicon controller manual lists SNMP v1, v2c, and v3. Community strings are user defined. No factory default was printed.
- Notes: No public NWORK-MIB file was found. Pull request #14 already updates Nevion MIB and OID files, so those files were not changed here.
- Source: https://www.manualsdir.com/manuals/782182/nevion-multicon-snmp.html?page=6
