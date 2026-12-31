# EIZO

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## DuraVision IP decoder and IP monitor

- PEN: 6713
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: the DX0211-IP installation manual publishes the MIB tree `eizo` `1.3.6.1.4.1.6713`, `securityAndSurveillance` `.2`, `decoder` `.2.1`. Trap `eventAction` is `1.3.6.1.4.1.6713.2.1.1.0.1`. `eventName` is `.1.1` and `eventMessage` is `.1.2`. The published tree has no model, serial, or firmware object.
- SNMP versions: DX0211-IP product page says the unit supports SNMP v1 and v2c
- Notes: The installation manual says an empty Read Community disables SNMP information acquisition, and that Trap Address and Trap Community must be set before event-rule traps work. Official download `ROOT-SECURITY-DECODER_1.00B.zip` contains `EIZO-ROOT-MIB`, `EIZO-SECURITY-MIB`, and `EIZO-DECODER-MIB`, revision 2021-02-03. All three modules passed `smilint -l 3` and compiled with pysmi. The download license forbids copying except one backup and forbids transfer without written consent, so the MIB files were not committed. Numeric OIDs from the published tree are in `OID/E/EIZO/OIDS.csv`.
- Source: https://www.eizoglobal.com/support/db/products/download/938
- Source: https://www.eizo.com/prodeizo/media/contentassets/2022/11/17/swnZL22_IM-03V27691G1-EN.pdf
- Source: https://www.eizo.com/products/duravision/dx0211-ip/

## ServiceNow use

Set a read community on the decoder before Discovery. Classify with sysDescr until a walk records a sysObjectID. Do not expect model or serial from the published EIZO decoder MIB.
