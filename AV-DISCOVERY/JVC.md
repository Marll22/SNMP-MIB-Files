# JVC

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

The IANA enterprise number is 46861, JVCKENWOOD Corporation.

## D-ILA projectors

- PEN: 46861
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: the D-ILA manuals display a MAC address in the network menu. They do not publish an SNMP MAC OID.
- Other useful OIDs: none published for projectors in the sources checked
- SNMP versions: not documented for the D-ILA projector manuals checked
- Notes: The D-ILA remote control guide documents LAN control on TCP port 20554. The projector answers `PJ_OK` and then expects a handshake. No projector SNMP MIB was found. Do not use the camera or NVR OIDs below for D-ILA projectors.
- Source: https://support.jvc.com/consumer/support/documents/DILAremoteControlGuide.pdf

## TK-HD9801 network camera

- PEN: 46861
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: trap OIDs published by the camera manual are jvcNwCamHeatbeat `1.3.6.1.4.1.46861.3.100.10.100.1`, image too dark `.100.10`, too dark cleared `.100.11`, image too bright `.100.12`, too bright cleared `.100.13`, out of focus `.100.14`, in focus `.100.15`, memory low `.100.50`, memory normal `.100.51`, too many connections `.100.60`, and camera restart `.100.100`.
- SNMP versions: the manual documents v1 GET, v2c GET and trap, and v3 GET. SET is not supported. Default read community is `public`. SNMP v1 and v2c are unchecked by default.
- Notes: The extended MIB file name is TK-HD9801.mib and is downloaded from the camera web UI. A public copy of that file was not found. The trap OIDs above are indexed as web-documented rows.
- Source: https://manual3.jvckenwood.com/jkpi/manual/security/b5a-4418jp/HDTBSYblqasjha.php

## VR-X9100 network video recorder

- PEN: 46861
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: nvrModelName `1.3.6.1.4.1.46861.4.200.1.1.2`. The manual example value is `VR-X9100`.
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: nvrVenderName `1.3.6.1.4.1.46861.4.200.1.1.1` example `Victor`; nvrCpuUsage `.4.200.1.2.4`; fan status `.4.200.101.1.1.1`; RAID status `.4.200.101.1.1.3`; HDD status `.4.200.101.1.1.4`.
- SNMP versions: the manual documents SNMP v2c for this recorder, with GET and trap supported and SET not supported. The community example is `public`.
- Notes: The extended MIB file name is JVCNVRMIB.txt and is copied from the recorder to USB. A public copy of that file was not found. Object OIDs were assembled from the manual tree `jvckenwood(46861).ProductCode(4).nvr(200)` plus the group and identifier columns. Instance `.0` for scalars is the usual SNMP instance and was not printed in the manual table.
- Source: https://manual3.jvckenwood.com/jkpi/manual/security/b5a-4986jp/BONDSYvwbmhoal.html

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware. Keep projector, camera, and recorder patterns separate.

## VN-H658 and VN-H658WP

- PEN: 46861
- Notes: Manual B5A-4228-00 marks factory SNMP OFF. Read community factory value is `public`. Write community factory value is `private`. SNMPv3 read/write security name is `public` and read-only security name is `private`. The camera can download a MIB file. Factory IP is `192.168.0.2`. UDP/161 is listed for SNMP. Do not use TK-HD9801 trap OIDs for this camera unless a walk shows that tree.
- Source: https://www32.jvckenwood.com/jvc/system/pro-dl/fls_dl/mn/B5A-4228-00.pdf
