# RFS, Altec AIR dryers, Deva DB2003, Inovonics 541/645, and related broadcast follow-ups

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are from published manuals, vendor MIB downloads, `snmptranslate`, and the stored P8400W module. IANA assigns enterprise 5351 to ATM S.A. Altec AIR and Puregas MIB files also use 5351. Do not classify a device as Altec AIR from PEN 5351 alone.

## Radio Frequency Systems MS Series 2 and MSV

- PEN: 12413. IANA lists Radio Frequency Systems. The IANA contact email is RFS.MIBSupport.
- Notes: MS Series 2 product coverage says the RF monitor supports SNMP and can send traps to a network operations center. The DataMiner RFS MSV Monitoring System connector uses SNMP to read forward power, reflected power, VSWR or return loss, and combiner and RF path status. No public RFS MIB file and no numeric MS or MSV OID were retrieved.
- Source: https://www.tvtechnology.com/equipment/rfs-ms-series-2-rf-monitor
- Source: https://docs.dataminer.services/connector/doc/RFS_MSV_Monitoring_System.html
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## Altec AIR and RFS BD4200W dehydrators

- PEN in the MIB files: 5351. IANA lists 5351 as ATM S.A.
- Model OID: P8400W `p8400WDvcModel` `1.3.6.1.4.1.5351.1.50.1.2`, resolved with `snmptranslate` from the stored module. P550W `p550WDvcModel` `1.3.6.1.4.1.5351.1.20.1.2`. P210W `p210WDvcModel` `1.3.6.1.4.1.5351.1.25.1.2`. P1500W `p1500WDvcModel` `1.3.6.1.4.1.5351.1.30.1.2`. P4200W `p4200WDvcModel` `1.3.6.1.4.1.5351.1.40.1.2`.
- Serial OID: P8400W `p8400WSerialNumber` `1.3.6.1.4.1.5351.1.50.1.15`. The same basic-group index 15 is `p550WSerialNumber` `1.3.6.1.4.1.5351.1.20.1.15`, `p210WSerialNumber` `1.3.6.1.4.1.5351.1.25.1.15`, `p1500WSerialNumber` `1.3.6.1.4.1.5351.1.30.1.15`, and `p4200WSerialNumber` `1.3.6.1.4.1.5351.1.40.1.15`.
- Firmware OID: P8400W `p8400WDvcVersion` `1.3.6.1.4.1.5351.1.50.1.3`. Matching firmware objects are `.20.1.3`, `.25.1.3`, `.30.1.3`, and `.40.1.3`.
- Other useful OIDs: P8400W alarm occur trap `p8400WAlarmOccur` `1.3.6.1.4.1.5351.1.50.101` and alarm clear `p8400WAlarmClear` `.102`.
- Notes: Altec AIR publishes MIB zips at https://www.altecair.com/product-support/snmp-files.html. The RFS BD4200W manual says the BD4200W MIB downloads from AltecAIR.com. The P4200W user guide prints default read community `public` and default write community `123456`. A June 2025 Altec firmware note says later dehydrator firmware adds SNMPv3 and a remote serial-number read. `AltecAirP8400W-MIB` passed `smilint -l 3`, compiled with mibdump, and is stored as `A/Altec AIR/AltecAirP8400W-MIB.mib`. `AltecAirP550W-MIB`, `AltecAIRP210W-MIB`, `AltecAirP1500W-MIB`, and `AltecAirP4200W-MIB` compiled with mibdump and `snmptranslate` resolved the identity objects, but `smilint -l 3` reports that the enterprise identifier registers an object identifier already registered by the module identity. Those four files were not committed. Puregas P200W and P200W2 files use the same enterprise 5351 and model node `1.3.6.1.4.1.5351.1.24`. Those files failed `smilint` with syntax errors and uppercase identifiers, so they were not committed. The Puregas files checked do not define a serial object. Model is `P200WDvcModel` `1.3.6.1.4.1.5351.1.24.1.2` and firmware is `P200WDvcVersion` `.1.3`.
- Source: https://www.altecair.com/files/snmp/AltecAIR-P8400W.zip
- Source: https://www.altecair.com/files/guides/P4200W_Series_UserGuide(100509225).pdf
- Source: https://www.manualslib.com/manual/2792801/Rfs-Bd4200w-Series.html
- Source: https://www.altecair.com/about-altecair/blog/061825-firmware-update-provides-added-features-and-benefits.html

## Deva Broadcast DB2003

- PEN: 35833. IANA lists Deva Broadcast Ltd.
- Other useful OIDs: the DB2003 manual prints `ptxFreq` as `1.3.6.1.4.1.35833.2003.3.1.1.1.4`. Port 1 uses instance `.0`, port 2 uses `.1`, and port 3 uses `.2`.
- Notes: The manual says DB2003 uses SNMP version 2 and downloads `DB2003-MIB.zip` from Settings, Device, SNMP Agent. The product folder identifies the unit by `sernum`. Firmware zips 1.5.1799 and 1.5.1805 contained a firmware image and release notes, not a MIB. The public downloads page does not offer the MIB. Pull request #14 already updates the Deva OID index and adds DB4000 and DB8000 modules, so this branch does not change those files. The manual screenshot shows default community values and says to change them. The extracted manual text does not print the default community strings.
- Source: https://www.decibel.ch/upfiles/documents/db2003-usermanual-28356.pdf
- Source: http://www.devabroadcast.com/downloads/db2003

## Inovonics 541 and 645

- PEN: 42111. IANA lists Inovonics, Inc.
- Notes: The 541 manual says the FM modulation monitor supports SNMP, default Mode is Disabled, default ports are 161 and 162, and factory communities are `public` and `private`. The MIB downloads from the unit web interface. The 645 SiteStreamer II manual says the same defaults and that the MIB downloads from the unit. Neither manual prints numeric OIDs. Existing Inovonics rows already record models 640 and 650, whose serial object is `serial` at `1.3.6.1.4.1.42111.<model>.2.1`. That pattern was not assumed for 541 or 645 because those MIB files were not retrieved. Pull request #14 already adds `INOVONICS-MODEL662-MIB`, so this branch does not change Inovonics files.
- Source: https://www.inovonicsbroadcast.com/uploads/541-manualrev6_august-2025-website-upload.pdf
- Source: https://www.inovonicsbroadcast.com/uploads/645-manual-reading.pdf

## Kathrein Smart Monitoring and antenna power meter

- PEN: 6437. IANA lists Kathrein Werke K.G. KATHREIN Digital Systems GmbH is a separate registration, 66341.
- Notes: The Kathrein Smart Monitoring brochure says SNMP on the data logger is a licensed option and that ANALYTICS can generate SNMP alarm traps. The broadcast catalogue lists an antenna monitoring power meter with SNMP v2.0 and v3.0. No public Kathrein broadcast MIB or numeric OID was retrieved. The existing Kathrein row covers the licensed UFW 800 headend option.
- Source: https://www.kathrein-bca.com/files/9980000097_smart-monitoring_k-gmbh.pdf
- Source: https://www.kathreinscala.com/files/kathrein-broadcast-new-edition-2023-nr.-9980100015.pdf

## SIRA Radio Systems

- Notes: SIRA Radio Systems, formerly SIRA Sistemi Radio, manufactures FM, VHF, and UHF antennas, combiners, filters, and switching units. The company pages checked describe passive RF products. No SIRA enterprise number was found in the local IANA list, and no SIRA MIB was found.
- Source: https://siraradiosystems.com/about-us/

## Myat coaxial switches

- Notes: BDI PDC-300, PCC-300, SWP-200, and ISC-200 manuals list Myat among supported motorized switch makers and say the controller is an SNMPv2 agent. The Myat switch wiring pages show contact closures. No Myat enterprise number or Myat MIB was found. Use the Broadcast Devices discovery row for the controller.
- Source: https://broadcast-devices.com/images/PDC-300%203%20RF%20Switch%20Antenna%20Controller%20Manual%20Rev%20B.pdf

## Gentner GSC3000 and VRC2000

- Notes: The GSC3000 manual describes dial-up, dedicated telephone, RF link, and serial connections. The VRC2000 overview describes DTMF telephone control, a voice synthesizer, and an RS-232 modem. The checked manuals do not mention SNMP or Ethernet.
- Source: http://gbppr.net/2600/GSC3000.pdf
- Source: http://pdf.textfiles.com/manuals/STARINMANUALS/ClearOne/Archive/VRC2000%20v0.0.PDF

## TFT modulation monitors

- Notes: TFT 844A, 923, and 732 product literature describes meters, RF inputs, and optional preselectors. The checked pages do not mention a network interface or SNMP. No TFT broadcast enterprise number was found. IANA lists 21115 as TFTEN SA, a different registrant.
- Source: https://bh.hallikainen.org/uploads/harold/TFTInc%20mm844a.pdf

## Modulation Sciences

- PEN: 22595. IANA lists Modulation Sciences Inc.
- Notes: No public Modulation Sciences MIB or numeric OID was found. The company registration remains in the IANA list.
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## ServiceNow use

Classify an RFS MS or MSV monitor only after a walk shows enterprise 12413. Do not classify Altec AIR or Puregas dryers from PEN 5351 alone, because IANA assigns 5351 to ATM S.A. After a walk confirms an Altec model string, read the model, firmware, and serial objects for that model node. Classify DB2003 from PEN 35833 and confirm `sernum` on a walk. Leave Inovonics 541 and 645 unclassified by a private sysObjectID until a live walk records one. Treat SIRA antennas, Myat switches, Gentner GSC3000 and VRC2000, and the TFT monitors checked here as devices without a published SNMP agent.
