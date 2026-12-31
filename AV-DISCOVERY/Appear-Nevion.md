# Appear and Nevion

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## Appear TV

- PEN: 23916
- sysObjectID: the DC1000/1100 user manual SW 2.04 prints `sysObjectID .1.3.6.1.4.1.23916` in `/etc/snmp/snmp.conf` and says not to change it. A 2008 SolarWinds post records DC1100 sysObjectID `1.3.6.1.4.1.23916`. A Check_MK plugin classifies devices whose sysObjectID starts with that prefix.
- sysDescr pattern: the same snmp.conf listing sets `sysDescr Appear TV`.
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: alarm table 1.3.6.1.4.1.23916.3.1.4.1. msgText is column 4. msgSeverity is column 13.
- SNMP versions: the SW 2.04 manual worked example uses SNMPv2c. A SolarWinds user reported that SNMPv1 with community public returned alarm text, while SNMPv2c returned no such instance for the same walk. That is a user report.
- Notes: The SW 2.04 manual prints the MMI `snmp.conf` values `rocommunity public` and `rwcommunity private`. The XC platform manual revision 3.40 says the read-only and read-write community strings are configurable in the GUI and names them public and private. Trap destinations default to IP `0.0.0.0`, which disables forwarding. The manual says MIB files are installed on the manager and does not give a public download URL. No Appear MIB file was found. DataMiner connector defaults `public` and `private` match the manual listing, but the connector page itself is not the factory statement.
- Source: https://github.com/mbirth/check_mk-plugins
- Source: https://thwack.solarwinds.com/discussion/83205/appeartv-device-monitoring
- Source: https://docs.centreon.com/pp/integrations/plugin-packs/procedures/hardware-devices-video-appeartv-snmp/
- Source: https://studylib.net/doc/27470339/dc1000
- Source: https://www.tellink.de/fileadmin/user_upload/documents/ATV_DataSheets/AppearTV-XC_Platform_User_Manual.pdf
- Source: https://thwack.solarwinds.com/discussion/69883/tell-us-your-unknown-devices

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
