# iDirect

SNMP identification notes for ServiceNow Discovery. The repository already stores `I/iDirect Technologies/IDIRECT-REMOTE-MIB.mib` and `OID/I/iDirect Technologies/OIDS.csv`.

## Evolution remote terminals and NMS proxy

- PEN: 13732, iDirect
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published as a dedicated model object in the stored module. `typeid` `1.3.6.1.4.1.13732.1.1.1.1.11` enumerates hub and remote roles.
- Serial OID: not published as a chassis serial object in the stored module. Trap object `trap-sn-id` `1.3.6.1.4.1.13732.99.96` is an Integer32 serial identifier used by traps.
- Firmware OID: not published in the stored module
- MAC OID: not published in the stored module
- Other useful OIDs: netmodem name `nmname` `1.3.6.1.4.1.13732.1.1.1.1.7`; chassis name `chassisname` `1.3.6.1.4.1.13732.1.2.1.1.2`; protocol processor name `ppname` `1.3.6.1.4.1.13732.1.3.1.1.2`.
- SNMP versions: not published in the sources checked
- Notes: The stored module LAST-UPDATED is `1101062010Z` and the description names iDX 3.3.0.0. `smilint -l 3` reports a missing revision for the last update and scalar registrations whose last subidentifier is zero. The stored file was left unchanged. A Cacti forum post says the NMS stores the MIB at `/usr/share/snmp/mibs/IDIRECT-REMOTE-MIB.txt` and that release 3.1 added an SNMP proxy agent.
- Source: I/iDirect Technologies/IDIRECT-REMOTE-MIB.mib
- Source: https://forums.cacti.net/viewtopic.php?t=28863

## ServiceNow use

Walk `1.3.6.1.4.1.13732` before classifying an iDirect NMS proxy. Use `nmname` and `typeid` for the netmodem table. Do not treat `trap-sn-id` as a chassis serial number.
