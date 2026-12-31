# Leader Electronics

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source.

## LV 5800A waveform monitor

- PEN: 20111
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: enterprise root `leader` is `{ enterprises 20111 }`. `lv5800` is `{ leader 10 }`. The Ethernet manual prints the enterprise MIB tables. The MIB file `lv5800.my` is downloaded from the instrument over FTP.
- SNMP versions: SNMPv1
- Notes: No public copy of `lv5800.my` was found. Numeric OIDs from the manual tables are indexed in `OID/L/Leader Electronics/OIDS.csv` as web-documented rows.
- Source: https://www.leader.co.jp/uploads/2018/03/lv5800aether_e_13_12.pdf

## LV5600 waveform monitor and LV7600 rasterizer

- PEN: 20111
- sysObjectID: the manual lists standard MIB-II `sysObjectID` as supported and does not print the returned value
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: `lv5600` is `{ leader 40 }` and `lv5600ST1` is `{ lv5600 1 }`, so the product tree starts at 1.3.6.1.4.1.20111.40.1. Trap manager 1 is `l40trapManagerIp1` 1.3.6.1.4.1.20111.40.1.9.1.1.1.0. LV7600 uses the same tree with `lv7600` names.
- SNMP versions: SNMPv2
- Notes: Default communities printed in the manual are read `LDRUser`, write `LDRAdm`, and trap `LDRUser`. The MIB file `lv5600.my` is saved from the instrument to USB or downloaded by FTP. LT4448 MIB files on the Leader support site require a member login.
- Source: https://www.leader.co.jp/uploads/2022/02/lv5600_7600_e_13_61.pdf
- Source: https://www.leader.co.jp/en/support/download/lt4448/

## LV5600W waveform monitor and LV7600W rasterizer

- PEN: 20111
- sysObjectID: the manual lists standard MIB-II `sysObjectID` as supported and does not print the returned value
- Other useful OIDs: `lv5600w` is `{ leader 46 }` and `lv5600wST1` is `{ lv5600w 1 }`, so the product tree starts at 1.3.6.1.4.1.20111.46.1. Trap manager 1 is `l46trapManagerIp1` 1.3.6.1.4.1.20111.46.1.9.1.1.1.0. LV7600W uses the same tree with `lv7600w` names.
- SNMP versions: SNMPv2
- Notes: Default communities printed in the manual are read `LDRUser`, write `LDRAdm`, and trap `LDRUser`. The MIB file `lv5600w.my` is saved from the instrument to USB or downloaded by FTP. The Leader OID index was not updated in this pass because PR #14 already modifies that file.
- Source: https://leaderphabrix.com/SoftwareDownloads/Leader/lv5600w_7600w_e_v8_fw87.pdf

## LV5300, LV5350, and LV7300 waveform monitor and rasterizer

- PEN: 20111
- sysObjectID: the manual lists standard MIB-II `sysObjectID` as supported and does not print the returned value
- Firmware OID: `l40sysInfoFirmware` `1.3.6.1.4.1.20111.40.1.2.6.1`
- Serial OID: not published in the sources checked. The serial number is printed on the rear label.
- Other useful OIDs: `lv5300` is `{ leader 40 }` and `lv5300ST1` is `{ lv5300 1 }`, so the product tree starts at `1.3.6.1.4.1.20111.40.1`. Trap manager 1 is `l40trapManagerIp1` `1.3.6.1.4.1.20111.40.1.9.1.1.1.0`. The manual says LV5350 and LV7300 use the same tree with `lv5350` or `lv7300` names.
- SNMP versions: SNMPv2
- Notes: Default communities printed in the manual are read `LDRUser`, write `LDRAdm`, and trap `LDRUser`. The MIB file `lv5300.my`, `lv5350.my`, or `lv7300.my` is saved from the instrument to USB or downloaded by FTP. The Leader OID index was not updated because PR #14 already modifies that file.
- Source: https://leaderphabrix.com/SoftwareDownloads/Leader/lv5300a_5350_7300_e_v28_fw87.pdf

## ServiceNow use

Classify Leader instruments from PEN 20111 together with sysDescr, because a product sysObjectID value was not printed in the manuals checked. Use the LV5600 trap-manager OID only after a walk confirms that tree.
