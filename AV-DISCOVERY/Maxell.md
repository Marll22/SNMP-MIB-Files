# Maxell

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## Projectors with Projector Web Control

- PEN: 50545
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: network guides say standard MIB-II sysName, sysLocation, and sysContact are available. Enhanced projector MIB objects are not published numerically in the guides.
- SNMP versions: not published in the sources checked
- Notes: MP-JW3501, MP-WU8101, MC-EU5001, and MC-WU5501 network guides say the enhanced MIB is downloaded from Port Settings in Projector Web Control. SNMP port enable, trap address, community name, and failure/warning traps are configured in the web UI, followed by Network Restart. Cold Start and Authentication Failure traps are documented. No public copy of the downloaded MIB was found. Maxell PJ Management Software v7.26 was unpacked earlier in this search and contained control DLLs, not MIB text files. The Maxell projector open-source notice lists Net-SNMP 5.4.1.2 and 5.7.2. Many Maxell models are Hitachi-derived; Hitachi projector notes are in Hitachi.md. The published `fpj2-ExMib.mib` header names Hitachi Maxell, Ltd.
- Source: https://res.cloudinary.com/iwh/image/upload/q_auto,g_center/assets/1/26/Maxell-MPJW3511-NetworkGuide.pdf
- Source: https://www.manuallib.com/download/2023-10-19/QM00973-1%20LCD%20Projector%20User's%20Manual%20(Detailed)%20Network%20Guide.pdf
- Source: https://biz.maxell.com/en/display_equipment/img/opensource_sw_license_infor.pdf
- Source: https://github.com/librenms/librenms/pull/15088

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
