# TT1260, Foxcom, Cavena, HQSound, Goldeneagle AM, and PointMaster follow-ups

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are recorded only when a checked source published them, when a stored MIB assignment was resolved with snmptranslate, or when a published walk printed the value. Pull request #14 head `4a940a91` was current before this commit. That branch does not change Tandberg Television, WorldCast, Foxcom, Cavena, or Dantel files. The RX1290 notes were already on the remote branch in `511e3e52`.

## Tandberg Television TT1260

- PEN: 1773. IANA lists Tandberg Television. Cisco/Tandberg collaboration endpoints use PEN 5596. Do not classify a TT1260 from PEN 5596.
- sysObjectID: a published SNMPv1 walk with community `public` recorded sysObjectID `1.3.6.1.4.1.1773.1.3.200`. The repository file `I/IETF/ETV-TT1260-MIB.mib` assigns `tt1260` as `{ modules 200 }`. snmptranslate resolved `modules` in the stored `ETV-Base-MIB` to `1.3.6.1.4.1.1773.1.3`, so that assignment is `1.3.6.1.4.1.1773.1.3.200`. The stored TT1260 module failed `smilint -l 3` because identifiers contain underscores, and it was not reindexed as a compiled MIB.
- sysDescr pattern: the same walk recorded `Tandberg TV TT1260 Professional MPEG Receiver`.
- Model OID: snmptranslate resolved `cfgProductName` to `1.3.6.1.4.1.1773.1.1.1.7`. The walk returned `TT1260` at instance `.0`.
- MAC OID: snmptranslate resolved `cfgHWAddress` to `1.3.6.1.4.1.1773.1.1.1.4`. The walk returned a hardware address at instance `.0`. The stored configuration MIB describes that object as the MAC associated with `cfgIPAddress`.
- Firmware OID: snmptranslate resolved `cfgUnitPackageReleaseVersion` to `1.3.6.1.4.1.1773.1.1.1.16`. The published walk excerpt checked for this note did not print that instance. Board software remains `cfgSoftwareVersion` `1.3.6.1.4.1.1773.1.1.3.1.4`.
- Serial OID: board serial column `cfgBoardSerialNumber` `1.3.6.1.4.1.1773.1.1.3.1.8`. The walk printed board serial strings in that table. Confirm the row index on the target unit.
- SNMP versions: the published walk used SNMPv1.
- Notes: The TT1260 reference guide for software 4.0.0 and later lists software option `TT1260/SWO/SNMP`, which enables SNMP for TANDBERG TDC and nCompass control systems. Grass Valley iControl lists plug-in `SNMP — Ericsson TT1260`, order `IC-SNMP-005`. The hamspirit walk used community `public`. That is the community used in the published walk, not a separately printed factory default. A SatService driver note says the IRD requires community `private` appended to the address. DataMiner connector defaults `public` and `private` are connector defaults.
- Source: https://www.hamspirit.nl/mediawiki/index.php/Tandberg_TT1260_snmpwalk_output
- Source: https://www.manualslib.com/manual/408645/Tandberg-Tt1260.html?page=75
- Source: `I/IETF/ETV-TT1260-MIB.mib`
- Source: `T/Tandberg Television/ETV-BASE-MIB.mib`
- Source: `T/Tandberg Television/ETV-CONFIGURATION-MIB.mib`
- Source: https://docs.dataminer.services/connector/doc/Tandberg_TT1260_SNMP.html
- Source: https://satservicegmbh.de/files/satnms/doc/MNC/manual/device-driver-descriptions-tandberg-tt1260-snmp.html

## Foxcom Sat-Light Apogee and PL700

- PEN: 5103. IANA lists Foxcom Ltd. OID repository 40889 is Global Invacom Ltd. The earlier catalog row placed Apogee 2052-7182 under PEN 40889. Classify a Foxcom Sat-Light management card from PEN 5103 after a walk confirms that enterprise.
- Notes: The 2052 Apogee datasheet says the management system supports SNMPv2C, RFC-1213 MIB-II, and private MIB files. The ordering line says the 2052-7182 package includes public MIBs. The PL700 main control processor datasheet prints the same SNMPv2C, MIB-II, and private MIB statement, and says trap destinations are configurable. A SatService driver for SatLight Platinum uses SNMP port 161 when the port is omitted. If both community names are omitted, that driver uses `public` for read and write. Those are driver defaults. The driver reads MAC address, software version, hardware revision, and per-slot RF and optical power. The checked driver page does not print numeric OIDs. No public Foxcom MIB file was retrieved. GitHub code search for a Foxcom MIB under enterprise 5103 did not return a MIB file.
- SNMP versions: SNMPv2C, as printed on the Apogee and PL700 datasheets.
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers
- Source: https://foxcom.com/wp-content/uploads/2024/09/2052-Data-Sheet-_v2_GF.pdf
- Source: https://foxcom.com/wp-content/uploads/2024/09/PL700-GF-Main-Control-Processor.pdf
- Source: https://satservicegmbh.de/files/satnms/doc/MNC/manual/device-driver-descriptions-foxcom-satlight-platinum.html

## Cavena STU

- PEN: 13392. IANA lists Cavena Image Products AB.
- Notes: The DataMiner Cavena STU connector uses SNMP on UDP port 161. Connector defaults are get community `public` and set community `private`. Those are connector defaults. The connector product table displays product name, type, version, and serial number, and the hardware table displays serial number and firmware version. The connector page does not print numeric OIDs or a MIB filename. GitHub code search for a Cavena STU MIB returned no file. Scientific Atlanta `subtitleLanguage` `1.3.6.1.4.1.1166.1.621.7.2.1` and Cisco `CISCO-DMN-DSG-SUBTITLES-MIB` objects under `1.3.6.1.4.1.1429` belong to receiver subtitle settings. Do not use those OIDs as Cavena STU identifiers.
- Source: https://docs.dataminer.services/connector/doc/Cavena_STU.html
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## Audemat HQSound Processor

- PEN: 5299. IANA lists WorldCast Systems, formerly Audemat.
- Model OID: the HQSound Processor 3.0.x manual trap table prints `sysSystemType` at `1.3.6.1.4.1.5299.16.1.1.7.0` as the equipment type string.
- Serial OID: the same table prints `sysSerialNumber` at `1.3.6.1.4.1.5299.16.1.1.6.0`.
- Firmware OID: the same table prints `sysVersionSoftware` at `1.3.6.1.4.1.5299.16.1.1.4.0`.
- SNMP versions: the manual says the agent conforms to SNMPv1 and SNMPv2c, and supports GET, SET, and SNMPv2c GETBULK.
- Notes: The manual says the MIB downloads from the SNMP agent page. Community and trap destination are configurable. The checked pages do not print a factory community. Do not reuse Audemat Control Silver branch `1.3.6.1.4.1.5299.1.1` or FM Monitor branches 15.17 and 15.18 for an HQSound processor.
- Source: https://www.manualslib.fr/manual/24715/Worldcast-Systems-Audemat-V-3-0-X.html?page=104
- Source: https://www.manualslib.fr/manual/24715/Worldcast-Systems-Audemat-V-3-0-X.html?page=43
- Source: https://www.manualslib.fr/manual/24715/Worldcast-Systems-Audemat-V-3-0-X.html?page=44

## Audemat Goldeneagle AM

- PEN: 5299.
- Serial OID: not printed in the checked manual pages. The DataMiner Goldeneagle AM connector displays serial number and software version on the General page and does not print the OID. Do not invent a serial OID under `1.3.6.1.4.1.5299.15`.
- Other useful OIDs: the Goldeneagle AM 4.0.x manual prints measurement value column `amreadingsvaluesvalue` as `1.3.6.1.4.1.5299.15.6.1.10.4.11.1.2.1.3`. The manual example reads channel 5 RF level at `1.3.6.1.4.1.5299.15.6.1.10.4.11.1.2.1.3.4.0`. Channel index starts at 0. Measurement 0 is RF level in dBuV times 10. Measurement 2 is AF level in dBr times 10. The alarm value column is printed as `1.3.6.1.4.1.5299.15.6.1.10.4.11.2.2.1.3`.
- Notes: The English Goldeneagle AM manual lists SNMP daemon port 161 and trap sending port 162. DataMiner connector defaults `public` and `private` are connector defaults. Branch 15 is also used by other Audemat monitors. Confirm the live branch on a walk before applying FM Monitor serial OIDs.
- Source: https://www.manualslib.fr/manual/504190/Worldcast-Systems-Audemat-Goldeneagle-Am.html?page=75
- Source: https://manualedistruzioni.it/audemat/computer-hardware/goldeneagle-am/user-manual/18rd4
- Source: https://docs.dataminer.services/connector/doc/Audemat_Aztec_Goldeneagle_AM.html

## Dantel PointMaster

- PEN: 994. IANA lists Dantel, Inc.
- Notes: Grass Valley iControl lists plug-in `SNMP — Dantel PointMaster 5.00`, order `IC-SNMP-218`. The PointMaster Eagle brochure says the product supports SNMP v1, v2, and v3. The checked brochure and iControl pages do not print a PointMaster MIB filename or numeric OID. The stored `WEBMON-EDGE-MATRIX-MIB` is the WebMon Edge-Matrix module. Do not apply WebMon serial, MAC, or product-type OIDs to PointMaster unless a walk shows that tree.
- SNMP versions: v1, v2, and v3, as printed on the PointMaster Eagle brochure.
- Source: https://manualzz.com/doc/65925732/grass-valley-icontrol-reference-guide
- Source: https://www.dantel.com/wp-content/uploads/2015/09/PointMaster-Eagle-Brochure-082415-final.docx.pdf

## Ericsson MediaPlex, iPlex, and nCompass

- PEN: the MediaPlex-20 user guide later printed skyStream (3511) and skyStreamMediaPlex (7). See `MediaPlex-TT4130-TT6120-followups.md`. iPlex and nCompass still have no printed enterprise path in the pages checked. Do not classify iPlex or nCompass from PEN 3511, Ericsson PEN 193, or Tandberg Television PEN 1773 unless a walk returns that enterprise.
- Notes: Grass Valley iControl lists `SNMP — Ericsson/Tandberg nCompass`, order `IC-SNMP-081`, `SNMP — Ericsson/Tandberg iPlex`, order `IC-SNMP-172`, and `SNMP — Ericsson/Tandberg MediaPlex`, order `IC-SNMP-173`. The iControl pages do not print a sysObjectID, serial OID, or MIB filename. The existing SkyStream EMR-5000 row remains a separate receiver record.
- Source: https://manualzz.com/doc/65925732/grass-valley-icontrol-reference-guide
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## ServiceNow use

Classify a TT1260 from sysObjectID `1.3.6.1.4.1.1773.1.3.200` together with `cfgProductName` `TT1260`, and only after the SNMP software option is enabled. Read the MAC from `cfgHWAddress.0`. Classify an HQSound processor from PEN 5299 together with `sysSerialNumber` `1.3.6.1.4.1.5299.16.1.1.6.0`. Classify a Foxcom Sat-Light card from PEN 5103 after a walk, and use the SatService driver community `public` only as a driver default. Do not classify Cavena STU, PointMaster, iPlex, or nCompass from a sysObjectID that the checked sources did not print.
