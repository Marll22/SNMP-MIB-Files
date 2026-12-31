# Spectra Logic, XenData, and remaining archive and lighting follow-ups

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are recorded only when a checked source published them or when a public MIB assignment was read and then computed from that assignment. Pull request #14 head `0d97374e` was current during this pass. This branch does not change Spectra Logic files already stored on main, and it does not change PR #14 OID files.

## Spectra Logic Strata, T950, T120, and Boa libraries

- PEN: 3478. IANA lists Spectra Logic.
- Strata serial OID: the stored `SPECTRA-LOGIC-STRATA-MIB` and `OID/S/Spectra Logic/OIDS.csv` define chassis serial `sChassisSerialNumber` `1.3.6.1.4.1.3478.6.2.1.1.1.6` and chassis model `sChassisModel` `1.3.6.1.4.1.3478.6.2.1.1.1.5`. `snmptranslate` resolved `sChassisSerialNumber`.
- Library MIB download: `http://support.spectralogic.com/python/tools/` served `MIBs-Version2.zip` dated 2018-01-15. The zip contains `SPECTRALOGIC-GLOBAL-REG.mi2`, `SPECTRALOGIC-GENERIC-TYPES-MIB.mi2`, `SL-HW-LIB-T950-MIB.mi2`, `SL-HW-LIB-T120-MIB.mi2`, and `SL-HW-LIB-BOA-MIB.mi2`. The current support portal download path redirected to a login page.
- Validation: `SPECTRALOGIC-GLOBAL-REG` line 6 is an uncommented dash separator, and smilint level 3 reported a lexical error. The library modules then failed to import that registration module. mibdump also failed. The library MIB files were not committed.
- T950 identity: the v2 T950 module assigns `slT950 ::= { slTSeries 1 }`, `slT950MIB ::= { slT950 1 }`, `slT950Objs ::= { slT950MIB 2 }`, `slT950LibraryObjs ::= { slT950Objs 1 }`, `slT950GeneralObjs ::= { slT950LibraryObjs 1 }`, and `slT950GeneralStatusObjs ::= { slT950GeneralObjs 1 }`. It assigns firmware `slT950GeneralStatusLibraryFirmware` `{ slT950GeneralStatusObjs 7 }` and serial `slT950GeneralStatusSerialNumber` `{ slT950GeneralStatusObjs 8 }`. The registration module assigns `spectralogic` `{ enterprises 3478 }`, `slHardware` `{ spectralogic 1 }`, `slLibraries` `{ slHardware 1 }`, and `slTSeries` `{ slLibraries 3 }`. Those assignments compute firmware `1.3.6.1.4.1.3478.1.1.3.1.1.2.1.1.1.7` and serial `1.3.6.1.4.1.3478.1.1.3.1.1.2.1.1.1.8`. snmptranslate was not used because the modules did not compile.
- T120 identity: the same registration path with `slT120 ::= { slTSeries 2 }` and serial `{ slT120GeneralStatusObjs 6 }` computes serial `1.3.6.1.4.1.3478.1.1.3.2.1.2.1.1.1.6` and firmware `1.3.6.1.4.1.3478.1.1.3.2.1.2.1.1.1.5`.
- Boa identity: `slBoa ::= { slTSeries 4 }` and serial `{ slBoaGeneralStatusObjs 8 }` compute serial `1.3.6.1.4.1.3478.1.1.3.4.1.2.1.1.1.8` and firmware `1.3.6.1.4.1.3478.1.1.3.4.1.2.1.1.1.7`. The Boa module identity is assigned `{ slModules 4 }`, the same module number the T950 module uses. Confirm a live walk before treating either module identity as a classifier.
- SNMP versions: the T200/T380/T680 user guide says Spectra Logic libraries use SNMPv2c. The default valid query community is `public`. The TFinity guide says T950 and TFinity use the same MIB file.
- BlackPearl: the NAS user guide says the MIB downloads from the unit under Configuration, Services and Protocols, SNMP. No public BlackPearl MIB file was retrieved.
- Source: http://support.spectralogic.com/python/tools/MIBs-Version2.zip
- Source: https://support.spectralogic.com/documentation/default-source/user-guides/t200-t380-t680-userguide.pdf
- Source: https://support.spectralogic.com/documentation/default-source/user-guides/tfinity-user-guide.pdf
- Source: OID/S/Spectra Logic/OIDS.csv

## XenData, Masstech, Front Porch Digital, SGL, and ADJ

- XenData: IANA lists 33934 as XenData Limited. The Archive Series software user manual text checked in this pass does not mention SNMP. No public XenData MIB was found.
- Masstech: IANA lists 26926 as Masstech Group, Inc. The Grass Valley STRATUS Masstech MDI page lists hostname, port 16888, and credentials, and does not mention SNMP. No public Masstech MIB was found.
- Front Porch Digital: DIVArchive notes describe DIVAmonitor and DIVAprotect. No public DIVArchive MIB was found. IANA lists 10135 as Front Porch Inc. That registration was not confirmed as Front Porch Digital, so it is not recorded as a DIVArchive PEN.
- SGL FlashNet: the checked product notes describe archive management and do not mention SNMP. No SGL FlashNet enterprise number was found. IANA lists 11006 as FlashNet Computers Ltd, which is a different organization.
- ADJ: the Wifi Net 2 manual lists Art-Net, sACN, DMX, and RDM, and the extracted text does not mention SNMP. NET 4 and NET 8 pages list the same lighting protocols. No ADJ enterprise number was found.
- Source: https://xendata.com/Assets_Products/XenData_Archive_Series_Software_User_Manual.pdf
- Source: https://wwwapps.grassvalley.com/manuals/gv_stratus_v5.0.1/core/x-cc/content/topic/atlas/config/r_mdimasstech.html
- Source: https://www.adj.com/cdn/shop/files/ADJ_Wifi_Net_2_-_User_Manual_-_EN.pdf

## ServiceNow use

Classify a Spectra Logic Strata system from the stored Strata MIB only after a walk returns enterprise 3478 objects. For a T950, T120, or Boa library, use the computed serial OID only after a walk returns that string. Do not add SNMP System OID rows for XenData, Masstech, Front Porch Digital, SGL FlashNet, or ADJ from this catalog.
