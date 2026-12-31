# Teracue ENC-100, ENC-200, ENC-300, DEC-200, and DEC-300 SNMP notes and AJA HELO manuals without SNMP

SNMP identification notes for ServiceNow Discovery. Pull request #14 head `2cf53b37` was current before this commit. That branch changes AJA MIB files and `OID/A/AJA Video Systems/OIDS.csv`. This commit does not change AJA MIB files, AJA OID files, or `OID/README.md`.

## Teracue ENC-200

- No Teracue name was found in the IANA enterprise registry checked on 2026-12-31.
- ENC-200 User Guide V1.8 says every ENC-200 since firmware 0.9.23 is delivered with an SNMP agent. The manager should be set to SNMPv2. SNMP uses ports 161 and 162.
- The Network/SNMP page recommends leaving the default GET community `public` and the default SET community `private`.
- Named traps are `enc200VideoLockStatus`, `enc200EncodingStatus`, `enc200GpioStatus`, and `enc200DestIpChanged`. Numeric trap OIDs were not printed.
- The guide names MIB files `TERACUE-ENC200-MIB.txt` and `TERACUE-SNMP-MIB.txt` from the Teracue IPTV Support Area. Those files were not retrieved. Guessed download URLs failed or redirected.
- ENC-200 datasheet ENC200-0412 lists SNMPv2 among the IP protocols.
- Source: https://www.easymanua.ls/teracue/enc-200/manual?p=30
- Source: https://www.easymanua.ls/teracue/enc-200/manual?p=31
- Source: https://www.spectratech.gr/Web/Teracue/pdf/ENC-200.pdf


## Teracue DEC-200

- DEC-200 User Guide V2.7 says every DEC-200 since firmware 1.37 is delivered with an SNMP agent. The manager should be set to SNMPv2. SNMP uses ports 161 and 162.
- The Network/SNMP page recommends leaving the default GET community `public` and the default SET community `private`. The MIB Browser setup page also says the default read community is `public` and the default write community is `private`.
- Named traps are `DEC200StreamLockStatus`, `DEC200DecodingStatus`, `DEC200GpioStatus`, and `DEC200SourceIpChanged`. Numeric trap OIDs were not printed.
- The guide names MIB files `TERACUE-DEC200-MIB.txt` and `TERACUE-SNMP-MIB.txt`. Those files were not retrieved.
- Source: https://manualzilla.com/doc/5756028/dec-200-user-guide

## Teracue ENC-100

- ENC-100 user manual page 36 recommends leaving the default GET and SET community values, and does not print those strings on that page.
- Page 38 says the default read community password is `public` and the default write community password is `private`. The manager should use SNMP version 2 and port 161.
- The manual names MIB file `TERACUE-ENC100-MIB.txt`. That file was not retrieved.
- Source: https://www.manualslib.com/manual/794736/Teracue-Enc-100-Mpeg-2-Encoder.html?page=38


## Teracue ENC-300

- ENC-300-HDSDI User Guide V1.5 says every ENC-300 since firmware 2.07_w39 is delivered with an SNMP agent. The manager should be set to SNMPv2. SNMP uses ports 161 and 162.
- The Network/SNMP page recommends leaving the default GET community `public` and the default SET community `private`. The MIB Browser setup page says the default read community is `public` and the default write community is `private`.
- Named traps are `enc300InputLockStatus`, `enc300EncodingStatus`, `enc300GpioStatus`, and `enc300DestIpChanged`. Numeric trap OIDs were not printed.
- The guide names MIB files `TERACUE-ENC300-MIB.txt` and `TERACUE-SNMP-MIB.txt`. Those files were not retrieved.
- Source: https://www.tonercable.com/pdf/ENC-300-HDSDI_User-Guide_V1.5.pdf

## Teracue DEC-300

- DEC-300 User Guide V1.3 release notes say firmware 1.30_w14 added SNMP support. The overview says remote network configuration is supported over SNMP, Telnet, and the local COM port. Default IP is `172.16.20.200`.
- The fetched V1.3 guide text does not print a default community, a MIB filename, or numeric OIDs. Do not copy ENC-300 or DEC-200 community defaults onto DEC-300 without a printed DEC-300 source.
- Source: https://www.tonercable.com/pdf/DEC-300-HDSDI_User-Guide_V1.3.pdf

## AJA HELO and HELO Plus

- PEN: 30641.
- HELO Installation and Operation Guide version 2.0r1 and HELO Plus Installation and Operation Guide version 2.0 document the web UI and REST API. The fetched manual texts do not mention SNMP.
- The official AJA SNMP MIB zip v1.0.0 contains FS modules only. Do not reuse FS product roots for HELO.
- Source: https://www.markertek.com/Attachments/Manuals/AJA%20Video/HELO-Manual.pdf
- Source: https://www.rcblogic.co.uk/images/product/PDFDocs/AJA_HELO-Plus_Manual_v2.0.pdf

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
