# Thrane & Thrane and Cobham SATCOM

SNMP identification notes for ServiceNow Discovery.

## SAILOR 800 / TT-7080 combined MIB

- PEN in the MIB: 33721, IANA `Thrane & Thrane`. IANA also registers 57924 as `Cobham SATCOM (Thrane & Thrane)`. The public MIB uses 33721.
- sysObjectID: not published as a fixed value in the sources checked
- Model OID: `ttSystemConfigModelNumber` `1.3.6.1.4.1.33721.3.1.1.1`
- Serial OID: `ttSystemConfigSerialNumber` `1.3.6.1.4.1.33721.3.1.1.2`. ADU serial is `tt7xxxAduUnitSerial` `1.3.6.1.4.1.33721.3.2.2.1.7000.3.4`.
- Firmware OID: `ttSystemConfigSoftwareVersion` `1.3.6.1.4.1.33721.3.1.1.4`
- Other useful OIDs: hardware part number `ttSystemConfigHardwarePartNumber` `1.3.6.1.4.1.33721.3.1.1.3`
- SNMP versions: SAILOR 900 and EXPLORER 8100 manuals say SNMP v2. SNMP is always enabled. Community string is `public`.
- Notes: The public file `thrane_tt7080_all_SMIv2.mib` is a combined SMIv2 module named `THRANE-TT7080-ALL-SMIV2-MIB`, version comment 1.57, LAST-UPDATED 201201030000Z. It passed `smilint -l 3` and compiled with mibdump. The file was committed as `T/Thrane & Thrane/THRANE-TT7080-ALL-SMIV2-MIB.mib`. The SAILOR 900 manual names a different file, `thrane_tt7090_all_SMIv2.mib`, downloadable from the ACU or Cobham eSupport. That TT-7090 file was not retrieved as a separate public download.
- Source: https://theswissbay.ch/pdf/_notpdf_/Sailor800/thrane_tt7080_all_SMIv2.mib
- Source: https://www.linksystems-uk.com/wp-content/uploads/support/SAILOR900IM-98-133400-F-var-A-screen.pdf
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## ServiceNow use

Query model, serial, and software version under `1.3.6.1.4.1.33721.3.1.1`. Walk `1.3.6.1.4.1.57924` as well if a Cobham unit answers on the later registration. Do not assume every SAILOR model implements the TT-7080 combined MIB.
