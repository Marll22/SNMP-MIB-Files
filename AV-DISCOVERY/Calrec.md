# Calrec

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources.

## Artemis and Apollo consoles

- PEN: 21784
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: manuals say console and router PCs run an SNMP agent that forwards System Status error and warning messages. Information messages are not sent. No OID table or MIB file was published in the manuals checked.
- SNMP versions: not published in the sources checked
- Notes: Trap destinations are configured in the SNMP agent web page. Default HTTP configuration port is 80.
- Sources: https://calrec.com/wp-content/uploads/2020/01/Artemis-Installation-Manual-926-149-Iss29-Lo.pdf ; https://calrec.com/wp-content/uploads/2019/10/Apollo-Installation-Manual-926-136-Iss25-Lo.pdf

## ServiceNow use

Expect trap-based status rather than a published inventory OID set. Do not invent Calrec OIDs.

## Brio, Hydra2, and Summa

- PEN: 21784
- Notes: The Hydra2 installation manual says all Calrec consoles and Master Router PCs provide an SNMP agent for System Status error and warning messages. Brio is named in that manual. The Artemis SNMP configuration figure shows trap port 162, and port 0 to disable a destination. The Summa user manual release notes mention an SNMP service. The Summa installation manual text checked in this pass does not print the localhost agent procedure.
- Source: https://calrec.com/wp-content/uploads/2019/10/Hydra2-Installation-manual-926-153-Iss-27-Lo.pdf
- Source: https://calrec.com/wp-content/themes/calrec/pdf/Summa%20User%20Manual%20(926-195%20Iss6%20V7.0-V8.1%20Lo).pdf
