# Datasat

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## AP20 and AP25

- PEN: 37326 Datasat Digital Entertainment; 41659 Datasat Technologies Ltd
- Notes: A 2014 Film-Tech thread says the AP20 documentation and GUI contain SNMP passages. The public AP20/AP25 remote command API documents Telnet on TCP 14500 with @SYSTEM, @IDENTIFY, and @HEALTH, including MAC address, temperatures, and voltages. No public Datasat MIB or numeric SNMP OID was found.
- Source: https://www.film-tech.com/ubb/f16/t001973.html
- Source: https://www.datasatdigital.com/download/55/ap25/2762/tn-h413_rev-d_ap20-ap25-remote-command-api.pdf

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
