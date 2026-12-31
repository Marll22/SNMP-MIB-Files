# Network Technologies ENVIROMUX

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## ENVIROMUX E-MICRO

- PEN: 3699, Network Technologies Inc
- Product node: `enviromuxMicro` `1.3.6.1.4.1.3699.1.1.12`
- Model OID: `deviceModel` `1.3.6.1.4.1.3699.1.1.12.1.100.2`
- Serial OID: `serialNumber` `1.3.6.1.4.1.3699.1.1.12.1.100.3`
- Firmware OID: `firmwareRevision` `1.3.6.1.4.1.3699.1.1.12.1.100.4`
- Other useful OIDs: `unitName` `1.3.6.1.4.1.3699.1.1.12.1.100.1`, `deviceLocation` `1.3.6.1.4.1.3699.1.1.12.1.100.6`
- SNMP versions: the E-MICRO manual says the agent supports SNMP v1, v2c, and v3.
- Notes: Official MIB `micro-v1-09.mib`, module `ENVIROMUXMICRO-MIB`, LAST-UPDATED `202504141400Z`, downloaded from the vendor firmware page. The module passed `smilint -l 3`, mibdump, and `snmptranslate`. The vendor release notes date MIB 1.09 to 2025-12-16 and say firmware 3.33 and later require that MIB. The published MIB places both E-MICRO and E-1W at `{ hardware 12 }`.
- Source: https://www.networktechinc.com/download/d-environment-monitor-micro.html
- Source: https://www.networktechinc.com/download/micro-v1-09.mib
- Source: https://www.networktechinc.com/download/enviromux-micro-mib-rls
- Source: https://www.networktechinc.com/pdf/man220.pdf

## ENVIROMUX E-1W

- PEN: 3699, Network Technologies Inc
- Product node: `enviromux1W` `1.3.6.1.4.1.3699.1.1.12`
- Model OID: `deviceModel` `1.3.6.1.4.1.3699.1.1.12.1.100.2`
- Serial OID: `serialNumber` `1.3.6.1.4.1.3699.1.1.12.1.100.3`
- Firmware OID: `firmwareRevision` `1.3.6.1.4.1.3699.1.1.12.1.100.4`
- SNMP versions: the E-1W product page lists SNMP among the notification methods.
- Notes: Official MIB `enviromux-1w-v1-04.mib`, module `ENVIROMUX-1W-MIB`, LAST-UPDATED `202503170200Z`. The vendor file omitted the `NOTIFICATION-TYPE` import. The committed copy adds that import, matching the earlier repository copy. After that change the module passed `smilint -l 3`, mibdump, and `snmptranslate`. Firmware notes say version 3.15 requires MIB v1.04. The published MIB places E-1W at the same `{ hardware 12 }` node used by E-MICRO.
- Source: https://www.networktechinc.com/download/d-environment-monitor-1wire.html
- Source: https://www.networktechinc.com/download/enviromux-1w-v1-04.mib
- Source: https://www.networktechinc.com/download/enviromux-1w-mib-rls
- Source: https://www.networktechinc.com/download/enviromux-1w-rls

## ENVIROMUX E-2D, E-5D, and E-16D

- Notes: Vendor MIB 1.24 files dated 2025-09-05 were downloaded. Their LAST-UPDATED value is `202507291000Z`, the same revision already stored in this repository. The downloaded files differ from the stored copies only by trailing blank lines, so the stored modules were left unchanged.
- Source: https://www.networktechinc.com/download/d-environment-monitor-16.html
- Source: https://www.networktechinc.com/pdf/man154.pdf
