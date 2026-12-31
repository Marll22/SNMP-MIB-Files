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
