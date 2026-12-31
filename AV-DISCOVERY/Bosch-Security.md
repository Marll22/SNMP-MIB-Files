# Bosch Security

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## VIDEOJET cameras and encoders

- PEN: 3967
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: `1.3.6.1.4.1.3967.1.1.1.6` (`serial-number` in the repository BSS-RCP-MIB)
- Firmware OID: not published in the sources checked
- MAC OID: `1.3.6.1.4.1.3967.1.5.1.1` (`mac-address`)
- Other useful OIDs: `unit-name` `1.3.6.1.4.1.3967.1.1.1.1`; `camname` `.1.1.1.3.1.1`; `video-alarm-state` `.1.3.1.1.1`. BVMS documents relay-output-state trap OID `1.3.6.1.4.1.3967.1.4.1.1.1.1.1`.
- SNMP versions: the camera knowledge base says the camera supports SNMP V1 and MIB-II. The configuration page offers v1 or v3.
- Notes: The MIB file is included in the camera firmware zip. Firmware 7.50 and below also serve commands at `http://camera-ip/snmp_cmds.htm`. The repository already contains `B/Bosch Sicherheitssysteme/BSS-RCP-MIB.mib`. The firmware zip was not re-downloaded in this pass. Praesideo audio uses a different PEN and is documented in `Bosch-Praesideo.md`.
- Source: https://knowledge.keenfinity-group.com/video-systems/article/how-to-activate-the-snmp-and-configure-sending-snm
- Source: B/Bosch Sicherheitssysteme/BSS-RCP-MIB.mib

## ServiceNow use

Enable SNMP and reboot the camera before Discovery. Use serial and MAC OIDs after a walk confirms they exist. Do not classify Praesideo audio interfaces from PEN 3967.
