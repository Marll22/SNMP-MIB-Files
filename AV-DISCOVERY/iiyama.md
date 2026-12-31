# iiyama

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## ProLite signage displays

- PEN: not published in the sources checked. No iiyama organization was found in the repository IANA file.
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: not published in the sources checked
- SNMP versions: not published in the sources checked
- Notes: The LAN and RS-232 application note documents a binary control protocol. LAN control uses TCP port 5000. The command summary includes serial-code get `0x15` and operating hours `0x0F`. SNMP is not listed in that note.
- Source: https://iiyama.com/f/0d98b8c87161756e80476763e9fd7a82_iiyama-lan-and-rs232c-commands-lhxx82s.pdf

## ServiceNow use

Do not expect an SNMP agent from the sources checked. Use the documented LAN protocol only outside SNMP Discovery.
