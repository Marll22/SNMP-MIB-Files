# BrightSign

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## BrightSign players

- PEN: 43369
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: BrightSign documents roSnmpAgent, which serves some standard MIBs such as system uptime. Custom OIDs are registered by the player script. A community plugin used 1.3.6.1.4.1.2021.9.1.9.1 through .6 for disk, HDMI, uptime, name, description, and LAN IP. Those OIDs sit under the net-snmp UCD branch, not under PEN 43369.
- SNMP versions: not published in the sources checked
- Notes: A player answers the custom OIDs only if the published script registered them. Do not treat those OIDs as a factory BrightSign MIB.
- Source: https://docs.brightsign.biz/develop/rosnmpagent

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
