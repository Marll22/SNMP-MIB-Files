# Alcorn McBride

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## V16Pro and V4Pro show controllers

- PEN: 32300
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: not published in the sources checked
- SNMP versions: not published in the sources checked
- Notes: The V Series Network Controllers guide lists SNMP among the Ethernet protocols of the V16Pro and V4Pro. No public MIB file or numeric OID was found. The later V4X guide documents WinScript Live, ASCII control, and default addresses, and does not list SNMP. Cisco NBAR documents the proprietary AMInet protocol on TCP/UDP 2639.
- Source: https://alcorn.com/library/manuals/man_v16pro.pdf
- Source: https://alcorn.com/library/manuals/man_v4x.pdf
- Source: https://www.iana.org/assignments/enterprise-numbers/

## ServiceNow use

Do not add a Discovery classifier from PEN 32300 alone. Wait for a walk or a published sysObjectID.
