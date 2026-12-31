# QVidium

SNMP identification notes for ServiceNow Discovery. Numeric OIDs below were resolved from the public MIB with `snmptranslate`.

## QVENC and QVDEC codecs

- PEN: 22459. IANA lists `QVidia Technologies, Inc.` The MIB organization is QVidium Technologies, Inc.
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not defined in `QVIDIUM-QVAVC-MIB`
- Serial OID: not defined in `QVIDIUM-QVAVC-MIB`
- Firmware OID: not defined in `QVIDIUM-QVAVC-MIB`
- MAC OID: not defined in `QVIDIUM-QVAVC-MIB`
- Other useful OIDs: video input present `netTxVideoStatsSignalPresent` `1.3.6.1.4.1.22459.1000.1.102.6`; receive bitrate `netRxStatsBitrate` `1.3.6.1.4.1.22459.1000.2.100.3`; network loss `1.3.6.1.4.1.22459.1000.2.103.1`; unrecovered packets `1.3.6.1.4.1.22459.1000.2.103.5`. Traps are `1.3.6.1.4.1.22459.1000.1000.1` through `.6`.
- SNMP versions: user manual v21 documents SNMP v1 and SNMP v2c traps
- Notes: The public firmware package `qvpro-app-292.pkg` contains `QVIDIUM-QVAVC-MIB.txt` and `QVIDIUM-QVAVC-V1-MIB.txt`. The SMIv2 module passed `smilint -l 3`, compiled with mibdump, and `snmptranslate` resolved the signal-present OID. The SMIv1 module could not load `RFC-1215` and was not committed. The MIB grants a non-exclusive license to use the specification for management of the codec. Manual v21 says default Telnet and SSH login is root/root. Trap destination is configured on the SNMP Trap Configuration page. The MIB does not define model, serial, or firmware objects, so those values need another source.
- Source: https://qvidium.tv/qvpro/qvpro-app-292.pkg
- Source: https://qvidium.tv/downloads/manuals/QVENC-QVDEC%20Manual-v21.pdf
- Source: Q/QVidium/QVIDIUM-QVAVC-MIB.mib

## ServiceNow use

Classify a QVidium codec only after a walk shows `1.3.6.1.4.1.22459.1000`. Do not expect serial or firmware from this MIB.
