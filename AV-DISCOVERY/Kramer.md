# Kramer

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## Kramer network devices

- PEN: 45986
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: Kramer Network manual documents SNMP trap actions from the management software. No Kramer device MIB file was found in this pass.
- SNMP versions: not published in the sources checked
- Serial command: Protocol 3000 documents `#SN?`. The response is `~nn@SN` followed by a 14-digit factory serial.
- Notes: Do not invent Kramer device OIDs. The Kramer ZyPer Management Platform manual says ZyPer SNMP uses `ZEEVEE-MIB.txt` from zeevee.com, with SNMPv2c and SNMPv3. That MIB is already stored under ZeeVee, enterprise 53995, not under Kramer PEN 45986.
- Source: http://warehousesound.com/r/kramerNETWORKmanual.pdf and https://cdn.kramerav.com/web/downloads/manuals/kramer_zyper-management-platform-user-manual.pdf
- Source: https://k.kramerav.com/downloads/protocols/protocol_3000_3.0_master_user.pdf

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.

## VP-551X

- PEN: 45986
- Notes: The VP-551X user manual lists default IP `192.168.1.39`, TCP port 5000, and UDP port 50000. The fetched manual text does not mention SNMP.
- Source: https://cdn.kramerav.com/web/downloads/manuals/kramer-vp-551x_um_rev_10.pdf
