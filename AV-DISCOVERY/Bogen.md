# Bogen

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources.

## Nyquist C4000 and E7000

- PEN: no Bogen Communications entry was found in the IANA enterprise-numbers file checked for this repository or in the live IANA listing searched.
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: the C4000 administrator guide says optional SNMP provides Linux server statistics. The same guide lists snmpd Version 5.9.3+dfsg-2 in a software inventory excerpt.
- SNMP versions: v1
- Notes: SNMP is optional on UDP port 161. Custom configuration can set community strings and enable traps. The guide does not publish a default community string. No Bogen private MIB was found. Amplifiers and speakers are not described as separate SNMP agents in the guides checked.
- Source: https://www.bogen.com/sites/default/files/2026-09/740-00064J%20C4000%20System%20Administrator%20Guide.pdf
- Source: https://www.bogen.com/sites/default/files/2025-06/740-00039G%20Nyquist%20Server%20Installation%20and%20Setup%20Guide.pdf

## ServiceNow use

If SNMP is enabled, expect a Linux host agent rather than a Bogen enterprise MIB. Classify with sysDescr only after a walk shows a stable string.
