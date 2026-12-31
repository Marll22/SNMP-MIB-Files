# Cisco / Tandberg

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited source.

## TelePresence codec SX/EX/MX and Webex Board

- PEN: 5596
- sysObjectID: 1.3.6.1.4.1.5596.150.6.4.1
- sysDescr pattern: Cisco or TANDBERG Codec sysDescr includes MCU model and S/N
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: Cisco employee post says SX20 supports SNMPv2 and only RFC1213 system OIDs. BMC lists EX90, SX10, SX20, and Webex Board 55 with the same sysObjectID, so sysDescr is required to tell models apart. MXP codecs used TANDBERG-MIB. The Cisco community paste of that MIB did not include a closing END, so the MIB file was not added.
- SNMP versions: SNMPv2c in the posted SX20 example
- Notes: Posted walk used community public. That is an example from the forum, not a Cisco factory-default statement in that post.
- Source: https://community.cisco.com/t5/telepresence-and-video-infrastructure/how-we-can-got-cisco-telepresence-sx20-oid-and-mib/m-p/2939375
