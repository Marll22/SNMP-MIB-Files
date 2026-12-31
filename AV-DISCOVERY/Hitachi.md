# Hitachi

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## Projectors using the Hitachi enhanced projector MIB

- PEN: 116
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: a LibreNMS pull-request comment quotes the header of FPJ2-EXMIB-MIB, file `fpj2-ExMib.mib`, organization Hitachi Maxell, Ltd., revision 3.3 dated 2015-04-08. That header places hitachi at enterprises 116, system at `{ hitachi 3 }`, projector at `{ system 37 }`, and fpj2 at `{ projector 2 }`, plus `systemExMib` `{ hitachi 5 }`, `projectorExMib` `{ systemExMib 37 }`, and `fpj2-ExMib` `{ projectorExMib 2 }`. Those roots are `1.3.6.1.4.1.116.3.37.2` and `1.3.6.1.4.1.116.5.37.2`. The full MIB text was not published in that comment. An EduGeek post names object `fpj2-Status-Error` and reports observed values 0 for OK and 8 for Filter Error. The numeric OID of that object was not published in the sources checked.
- SNMP versions: not published in the sources checked
- Notes: Hitachi network guides say the projector web UI can download a MIB file, and that SNMP traps can be enabled for failures and warnings. Standard MIB-II sysName, sysLocation, and sysContact are documented. No public copy of the projector MIB was found. Christie LHD720i units manufactured by Hitachi are already noted in Christie.md. The repository Hitachi MIBs are server and IPMI modules, not projector modules.
- Source: https://github.com/librenms/librenms/pull/15088
- Source: https://www.hitachi.com/content/dam/hitachi/au/en_au/product-support/large-venue-projectors/MPWU8101W-MPWU8101B-Users-Manual-Network-Guide.pdf
- Source: https://www.edugeek.net/forums/topic/190558-projectors-snmp/

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
