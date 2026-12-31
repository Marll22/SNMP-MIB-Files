# Itelco

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## MEX II / ModEx exciters and gap fillers

- PEN: 21138. IANA registers 21138 as Electrosys S.r.l. The IT-MIB organization text names Itelco-Electrosys s.r.l. and states that IANA allocated 21138 to Itelco s.r.l.
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: product type is `itmex2atscSystemInstrumentType` `1.3.6.1.4.1.21138.36.1.2` on the ATSC MIB. The same relative objects exist on ISDBT `.35.1.2`, ATSC 3.0 `.37.1.2`, ATV `.39.1.2`, and gap filler `.40.1.2`.
- Serial OID: `itmex2atscSystemInstrumentKU` `1.3.6.1.4.1.21138.36.1.1`. The MIB description says this object is the instrument serial number. Matching objects are `.35.1.1`, `.37.1.1`, `.39.1.1`, and `.40.1.1`.
- Firmware OID: `itmex2atscSystemInstrumentSWRev` `1.3.6.1.4.1.21138.36.1.3`. Matching objects are `.35.1.3`, `.37.1.3`, `.39.1.3`, and `.40.1.3`.
- MAC OID: not published in the sources checked
- Other useful OIDs: module roots are IT-MIB `1.3.6.1.4.1.21138`, ISDBT `{ it 35 }`, ATSC `{ it 36 }`, ATSC 3.0 `{ it 37 }`, ATV `{ it 39 }`, and gap filler `{ it 40 }`. The ISDBT MIB defines SNMP service enable objects and community-string objects under the communications subtree. Those community objects are writable configuration values, not a published factory default.
- SNMP versions: Broadcast Electronics lists the files as SNMP v2 MIB files for Itelco MEX II and BE ModEx UHF/VHF exciters and the CCU.
- Notes: Official files were downloaded from the Broadcast Electronics support article. `IT-MIB`, `ITMEX2ATSC-MIB`, `ITMEX2GAPFILLER-MIB`, `ITMEX2ISDBT-MIB`, `ITMEX2ATV-MIB`, and `ITMEX2ATSC30-MIB` passed `smilint -l 3`, compiled with pysmi, and resolved with `snmptranslate`. The IT-MIB copyright notice authorizes reproduction when that notice is kept. `ESSV700_1_0.mib` for the CCU failed `smilint` and was not committed. IANA 12673 is iTelco Communications, Inc., a different registration from the 21138 tree used by these MIBs.
- Source: https://support.bdcast.com/support/solutions/articles/48001210548-uhf-vhf-exciter-ccu-snmp-v2-mib-files
- Source: I/Itelco/IT-MIB.mib and the product MIB files in that folder

## ServiceNow use

Classify these exciters only after a walk shows the 21138 tree. Use the instrument type, serial, and software-revision OIDs for the modulation standard that matches the loaded MIB. Do not classify them from PEN 12673.
