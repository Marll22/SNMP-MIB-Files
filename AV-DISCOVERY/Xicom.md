# Xicom Technology

SNMP identification notes for ServiceNow Discovery.

## Satellite amplifiers

- PEN: 30679, Xicom Technology
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked. The serial protocol ID query returns model, serial, firmware, and compile date. That serial response is not an SNMP OID.
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: a DataMiner discussion records `ampAdvancedStatus` at `1.3.6.1.4.1.30679.2.2.2.3.10`. The discussion says byte 4 of that status reports waveguide switch positions, citing Xicom document MNC-0801-001.
- SNMP versions: not published in the sources checked
- Notes: The DataMiner CEFD Xicom Generic SNMP connector uses port 161. Its listed get community `public` and set community `private` are connector defaults, not a published Xicom factory default. No public Xicom MIB file was found.
- Source: https://community.dataminer.services/question/cefd-xicom-generic-snmp-redundancy-switching-at-the-hpas/
- Source: https://catalog.dataminer.services/details/c864ad26-2a6f-4268-a8e7-32c6bb964cd1
- Source: https://www.iana.org/assignments/enterprise-numbers

## ServiceNow use

Use PEN 30679 only after a walk confirms that enterprise tree. Do not invent a serial OID from the serial-protocol ID response.
