# Antrica

SNMP identification notes for ServiceNow Discovery. Every OID below is taken from the cited source or from the committed MIB.

## ANT-35100A and ANT-35100H encoders

- PEN used by the MIB: 40686. IANA assigns 40686 to Issac Systems Inc. The KEX-TABLE-MIB organization string is `www.truen.co.kr`. Do not treat 40686 as an Antrica IANA registration.
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked. The SNMP test guide example device model is `ANT-35100 (4002)`.
- Serial OID: not published in the sources checked
- Firmware OID: `swVersion` `1.3.6.1.4.1.40686.1.1.3`
- MAC OID: not published in the sources checked
- Other useful OIDs: `hwVersion` `1.3.6.1.4.1.40686.1.1.2`, `enterpriseOidNum` `.1.1.1`, `cableConStatus` `.1.2.1`. Channel table base is `1.3.6.1.4.1.40686.1.2.4.1`, with `chCurBitRate` column 7 and `chCurFrameRate` column 11. Traps include video loss, cable disconnect/connect, motion, and sensors 1-4 under `1.3.6.1.4.1.40686.1.3`.
- SNMP versions: the test guide lists SNMP v1, v2c, and v3. Agent port 161, trap port 162.
- Notes: Communities printed in the test guide are `public` for read-only and `private` for read-write. `KEX-MIB.TXT` was fetched from the public Antrica download directory, passed `smilint -l 3` with 0 errors, compiled with pysmi, and resolved `swVersion` with `snmptranslate`. The committed file is `A/Antrica/KEX-MIB.mib`. `KEX-TABLE-MIB.TXT` failed `smilint` because `MODULE-IDENTITY` is not imported and the module mixes SMIv1 and SMIv2 syntax. Those table objects are indexed as web-documented rows. Direct curl downloads from downloads.antrica.com returned HTTP 403 Cloudflare challenge; the MIB text was retrieved through the fetch tool.
- Source: https://downloads.antrica.com/Encoders/ANT-35100A/Application-Notes/SNMP_Info/KEX-MIB.TXT
- Source: https://downloads.antrica.com/Encoders/ANT-35100A/Application-Notes/SNMP_Info/KEX-TABLE-MIB.TXT
- Source: https://downloads.antrica.com/Encoders/ANT-35100A/Application-Notes/SNMP_Info/ANT-35100_SNMP_Feature_Test_Guide.pdf

## ISEC LAN-HD265

- Notes: The Japanese ISEC manual says LAN-HD265 series devices can be monitored with SNMP and names the same MIB files `KEX-MIB.TXT` and `KEX-TABLE-MIB.TXT`. It cites enterprise 40686 and channel status objects `chCurBitRate` and `chCurFrameRate`.
- Source: https://isecj.jp/manual/transfer/common-snmp/

## ServiceNow use

Classify these encoders from a walk of `1.3.6.1.4.1.40686.1.1` together with `swVersion`. Do not classify them from IANA PEN 40686 alone, because that number is registered to Issac Systems Inc.
