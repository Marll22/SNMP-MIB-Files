# Netgear AV

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources.

## M4250 AV Line

- PEN: 4526
- sysObjectID: not published as a model-specific value in the sources checked. The CLI manual says `show sysinfo` prints the system object ID.
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: standard IF-MIB is listed among supported MIBs
- Other useful OIDs: firmware notes for 13.0.5.16 add `agentPortSpeedDuplexStatus` at `1.3.6.1.4.1.4526.10.1.2.13.1.56` and `boxServicesFanControlMode` at `1.3.6.1.4.1.4526.10.43.1.21`. A public M4250 reader also uses Netgear PoE objects `1.3.6.1.4.1.4526.10.15.1.1.1.1` and `.2`, plus DHCP bindings under `1.3.6.1.4.1.4526.10.12.3.2.1`.
- SNMP versions: the datasheet lists SNMP among management features. The public reader documents SNMPv2c and SNMPv3.
- Notes: The M4250 support page lists MIB version 13.0.7.7 downloads. Guessed zip URLs returned HTTP 403. The firmware zip contains only release notes and the `.stk` image, not MIB files. The repository already stores a large Netgear MIB set, including `NETGEAR-SWITCHING-MIB`. Those files were not replaced in this pass. The two firmware-note OIDs were not found in the current `NETGEAR-SWITCHING-MIB` text.
- Source: https://www.netgear.com/support/product/m4250
- Source: https://kb.netgear.com/000067277/M4250-Firmware-Version-13-0-5-16
- Source: https://www.downloads.netgear.com/files/GDC/M4250/M4250_Datasheet.pdf
- Source: https://www.downloads.netgear.com/files/GDC/M4350/M4350_CLI_Manual_EN.pdf

## ServiceNow use

Use the existing Netgear switch classifiers for M4250 only after a walk records the sysObjectID. Poll the firmware-note OIDs only on firmware that the release notes say implements them.
