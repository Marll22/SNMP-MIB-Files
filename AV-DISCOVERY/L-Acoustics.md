# L-Acoustics

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources.

## LA4X and related amplified controllers

- PEN: 38534
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: packets posted on a public Companion issue decode as SNMPv1 with community `public`. Power mode is `1.3.6.1.4.1.38534.1.4.1.0`. Output mute is `1.3.6.1.4.1.38534.1.6.1.1.4.X`, where X is the output number. A later comment on that issue decoded the same packets as `1.3.6.1.4.1.130.173...`; that decode does not match the packet bytes. IANA PEN 38534 is L-ACOUSTICS.
- SNMP versions: SNMPv1 in the posted packets
- Notes: The March 2023 AV control systems bulletin says SNMP documentation is available by contacting avcontrol@l-acoustics.com. The January 2026 bulletin describes an HTTP API for current amplified controllers. Current voice-alarm bulletins describe L-COM or HTTP APIs. Older voice-alarm bulletin v5.0 lists SNMP. A 2026 Companion comment says SNMP is only required for devices on old firmware.
- Sources: https://github.com/bitfocus/companion-module-requests/issues/276 ; https://lacoustics-dandd.com/wp-content/uploads/2023/12/L-Acoustics_AV_control_systems.pdf ; https://docs5.mxevenement.com/PIEC21-1970.pdf

## ServiceNow use

Use the decoded OIDs only for older firmware after a walk confirms them. Prefer the vendor HTTP API notes for current firmware. Do not use the incorrect `130.173` decode.
