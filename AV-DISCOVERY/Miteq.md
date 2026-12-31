# Miteq

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are taken from the cited product manuals. No public Miteq MIB file was retrieved.

## Block converters and outdoor converters

- PEN: 14994, MITEQ, Inc. Narda Miteq now sells this product line. IANA still lists 14994 as MITEQ, Inc.
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: outdoor block converters and translators, firmware documents 166563 and 170377, `model` `1.3.6.1.4.1.14994.25.19127.1.16`. The manual says this object returns the model number.
- Serial OID: DNB block downconverters, firmware document 163995, `srlNum` `1.3.6.1.4.1.14994.25.163995.1.24`. The manual says this object returns the serial number. The outdoor-converter table checked in this pass did not print a serial object.
- Firmware OID: DNB `firmRev` `1.3.6.1.4.1.14994.25.163995.1.23`. The manual says this object returns the firmware document number and revision status.
- MAC OID: not published in the sources checked
- Other useful OIDs: DNB internal temperature `temp` `1.3.6.1.4.1.14994.25.163995.1.27`; inventory id `invId` `.1.28`; voltage `vltg` `.1.29`. Outdoor converter status `1.3.6.1.4.1.14994.25.19127.1.13` and title `.1.17`. The general section present in all products includes `readCommunity` `1.3.6.1.4.1.14994.1.1` and `firmwareLoad` `.1.8`.
- SNMP versions: manuals say the units support SNMP. A version number was not printed in the pages checked.
- Notes: Manuals say the MIB file is available from MITEQ and must not be modified. Grass Valley iControl names the NSU MIB `MITEQ-172138`. No public copy of that file was found. Product OIDs include the firmware document number, so a classifier must match the firmware branch rather than one shared serial OID. The outdoor-converter note prints one LNA-limit OID as `11.3.6.1.4.1.4994.25.19127.1.6`, which does not match the surrounding `1.3.6.1.4.1.14994` rows. That printed value was not indexed.
- Source: https://www.manualslib.com/manual/1792543/Miteq-Dnb1-3-8tr-Inv.html?page=61
- Source: https://www.nardamiteq.com/docs/25T060REVI.PDF
- Source: https://www.manualslib.com/manual/1849090/Miteq-Rl1-095145.html?page=46

## ServiceNow use

Classify a Miteq converter only after a walk confirms `1.3.6.1.4.1.14994.25` and the firmware document branch. Use `srlNum` on firmware 163995. Use `model` on firmware 19127. Do not assume every Miteq product uses the same serial OID.

## Modulator 172138 and NSU1

- Notes: iControl names MIB `MITEQ-172138` for the NSU plug-in and does not print numeric alarm OIDs. No public copy of that MIB was retrieved. Do not reuse the DNB serial OID on a 172138 unit without a walk. See `MTM400-Route6000-VF0037-Sencore-followups.md`.
