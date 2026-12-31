# Barix

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources.

## Barionet, Exstreamer, Instreamer, and Annuncicom

- PEN: 17491
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: `netHostName` `1.3.6.1.4.1.17491.3.1.1`. Barionet relay 1 is `1.3.6.1.4.1.17491.1.1.2.1.2.1`. Digital input 1 is `.1.1.2.1.2.201`. Product branches in the committed MIB are barionet `.1.1`, exstreamer `.1.2`, instreamer `.1.3`, and annuncicom `.1.4`.
- SNMP versions: Streaming Client technical documentation says SNMPv1 on UDP 161, traps on UDP 162, and names `BARIXAUDIOSNMP.MIB` in the firmware kit.
- Notes: Barionet help says the MIB is served at `/barionet.mib` and that set operations use community `private` by default. The repository already contains `B/Barix/BARIX-MIB.mib` and `BARIX-ABCL-TRAPS-MIB.mib`. The official wiki file `https://wiki.barix.com/images/Barix.mib.txt` is version 1.1 dated 26 Apr 2011 and adds `bcl`, `informacast`, and `boot` nodes. That wiki file failed `smilint -l 3` and was not used to replace the repository MIB. The new nodes were indexed as web-documented OIDs.
- Source: https://help.barix.com/knowledgebase/how-do-i-read-an-i-o-register-using-snmp
- Source: https://help.barix.com/barionet/barionet-mib-i-o-object-identifiers
- Source: https://wiki.barix.com/images/Barix.mib.txt

## ServiceNow use

Walk PEN 17491 and `netHostName` after confirming the device answers SNMP. Use the Barionet I/O OIDs only for Barionet hardware.
