# Polycom / Poly

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

The repository already contains `P/Polycom/POLYCOM-BASE-MIB.mib`, `POLYCOM-ENDPOINT-MIB.mib`, `POLYCOM-VIDEO-MIB.mib`, and `POLYCOM-RMX-MIB.mib`. OID index: `OID/P/Polycom/OIDS.csv`.

## RealPresence Group and endpoints using POLYCOM-ENDPOINT-MIB

- PEN: 13885
- sysObjectID: not published in the sources checked
- sysDescr pattern: LibreNMS Studio X50 test data records sysDescr `Videoconferencing Device`
- Model OID: identityDeviceModel `1.3.6.1.4.1.13885.101.1.1.4`. LibreNMS Studio X50 test data returns `StudioX50`
- Serial OID: identityDeviceSerialNumber `1.3.6.1.4.1.13885.101.1.1.5`
- Firmware OID: identitySoftwareInfo `1.3.6.1.4.1.13885.101.1.1.1`
- MAC OID: not published in the sources checked
- Other useful OIDs: identityDeviceType `1.3.6.1.4.1.13885.101.1.1.3`; identityStatus `.1.1.6`. Legacy video products use enterprise 2684. RMX MCU sysObjectID `1.3.6.1.4.1.13885.9.1.10.1` is listed by Netdata as RMX 2000.
- SNMP versions: Group Series 4.0 documents v1 and v2c. Group Series 6.0 documents v1, v2c, and v3. Poly Studio X and G7500 support SNMP versions 1, 2c, and 3. HP support says SNMPv3 is enabled by default and that Poly does not support SNMP write operations.
- Notes: Administrator guides give default read-only community `public`. Studio X, G62, and G7500 download the MIB from Servers > SNMP > Download MIB. SNMP must be enabled. LibreNMS polycomLens detection file lists sysObjectID `.1.3.6.1.4.1.2684` with a comment naming DELLEMC-OS10; that detection entry looks wrong and should not be copied into a classifier. Classify Studio and Group endpoints with identityDeviceModel after confirming PEN 13885.
- Source: POLYCOM-ENDPOINT-MIB already in this repository
- Source: https://support.hp.com/us-en/document/ish_9047541-9330200-16
- Source: https://h30434.www3.hp.com/t5/Poly-Video-Conferencing-Knowledge-Base/FAQ-How-do-I-find-Simple-Network-Management-Protocol-SNMP/ta-p/9568659
- Source: https://github.com/librenms/librenms/commit/9785522d133ae5fd3d685ce9d60dac284afcaf2c

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.

## G7500 and Studio X snmp.enable default

- PEN: 13885
- Notes: Parameter guide 4.1.0 says `snmp.enable` default is False and `snmp.community` default is `public`. SNMPv3 enable default is True. SNMP must be enabled before the other SNMP parameters can be configured.
- Source: https://kaas.hpcloud.hp.com/pdf-public/pdf_8740172_en-US-1.pdf
