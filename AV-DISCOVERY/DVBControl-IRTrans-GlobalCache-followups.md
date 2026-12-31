# DVB Control, Met One, IRTrans, Global Cache, and remaining iControl follow-ups

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are recorded only when a checked source published them. Pull request #14 head `2310d395` was current at the start of this pass. That commit adds T-VIPS `VIGW` MIB files and updates `OID/N/Nevion/OIDS.csv`, so this branch did not copy those MIB files or change that OID index. PESA and the earlier intercom, router, optical, and facility notes were already on the remote branch in `66772dc9`.

## DVB Control DVBMosaic and DVBMonitor

- PEN: no IANA registration named DVB Control was found in the 2026-12-29 enterprise-numbers file. IANA lists 2696 as Digital Video Broadcasting (DVB).
- Serial OID: the stored ETSI module `DVB-MGSYSTEM-MIB` defines `mgSysSerialNumber` `1.3.6.1.4.1.2696.3.1.8`. That object belongs to the DVB Measurement Group tree. The DVBMosaic manual does not say the mosaic agent implements that module.
- Firmware OID: the same stored module defines `mgSysVersion` `1.3.6.1.4.1.2696.3.1.9`.
- Other useful OIDs: `mgSysObjectID` `1.3.6.1.4.1.2696.3.1.2`. The repository already stores `D/DVB/DVB-MGSYSTEM-MIB.mib`, `DVB-MGTR101290-MIB.mib`, and `DVB-MGSIGNALCHARACTERISTICS-MIB.mib`, and indexes them in `OID/D/DVB/OIDS.csv`.
- Notes: The DVBMosaic user manual dated May 2024 says SNMP can signal freeze, black, silence, input lost, PID lost, service lost, encryption, aspect ratio, and ETR-290 Level 1 conditions. The manual says `DVB-DCSYSTEM-MIB.mib` is installed in `Program Files\DVBControl\DVBMosaic`. The community name, listen port, and trap destination are configurable. The fetched manual text does not print a factory community, a listen-port default, or numeric trap OIDs. GitHub code search for `DVB-DCSYSTEM-MIB` returned no file, so that module was not committed. The release notes say version 1.1.24.1 extended the MIB with `dmStatusEntry` and `dcSystemStatus`, and version 3.0.2 added a channelStatus OK state. Grass Valley iControl lists plug-in `DVBMonitor`, order `IC-SNMP-222`. The checked iControl page does not print a MIB filename or numeric OID. DataMiner documents an older DVBMosaic connector that polls SNMP with default communities `public` and `private`, and a later connector that uses HTTP for polling and SNMP only for traps. Those community values are connector defaults.
- Source: https://www.dvbcontrol.com/download/DVBMosaicManual.pdf
- Source: https://www.dvbcontrol.com/dvbmosaic/release/
- Source: https://catalog.dataminer.services/details/e85236c3-fb49-4eae-a425-9c3f27e27095
- Source: https://www.manualsdir.com/manuals/795995/grass-valley-icontrol-supported-devices-v2.html?page=26
- Source: D/DVB/DVB-MGSYSTEM-MIB.mib

## Met One Instruments

- PEN: no IANA registration named Met One Instruments was found in the 2026-12-29 enterprise-numbers file.
- Notes: Grass Valley iControl lists the Met One 50.5 wind sensor as an automatic weather-system device. The fetched iControl page does not list an SNMP plug-in order number for that sensor. The 50.5 data sheet lists analog voltage, RS-232, and optional SDI-12, RS-422, or RS-485 outputs. The checked data sheet and operation-manual excerpts do not mention SNMP. The BAM 1020 manual lists RS-232, RS-485, USB, and Ethernet, plus Modbus on the serial ports. The STANDARD 7500 command specification prints Modbus register 201 as the serial-number string and register 205 as the model, part number, and revision string. Those are Modbus registers. The fetched BAM 1020 manual text and the 7500 command specification do not mention SNMP.
- Source: https://www.manualsdir.com/manuals/795995/grass-valley-icontrol-supported-devices-v2.html?page=46
- Source: https://metone.com/wp-content/uploads/pdfs/50-5-solid-state-wind-sensor.pdf
- Source: https://metone.com/wp-content/uploads/2024/02/BAM-1020-9805-Manual-Rev-G-Reduced.pdf
- Source: https://metone.com/wp-content/uploads/2021/08/BAM-1020-STANDARD-7500-Commands-Rev-C.pdf

## IRTrans LAN Controller XL

- PEN: no IANA registration named IRTrans was found in the 2026-12-29 enterprise-numbers file.
- Other useful OIDs: the iControl supported-device guide polls RFC 1213 `sysUpTime` `1.3.6.1.2.1.1.3` for restart detection. The same page names driver points `hw_revision`, `sw_version`, `serial_number`, `fault_input_1`, `fault_input_2`, `power_A_status`, `power_B_status`, `control_source`, `fp_force_mode`, `input_contact_closure`, `switch_mode`, `switch_state`, and `fault_output`. Those names are driver point names. The guide does not print numeric OIDs for them.
- Notes: The plug-in name is `SNMP — IRTrans LAN Controller XL`, order `IC-DR-016`. The IRTrans LAN Controller hardware guide says client communication uses TCP/UDP port 21000, that DHCP is the default, and that the fallback address is `192.168.0.32` when no DHCP server answers. The fetched hardware-guide text does not mention SNMP. No public IRTrans MIB was found.
- Source: https://www.manualsdir.com/manuals/795995/grass-valley-icontrol-supported-devices-v2.html?page=44
- Source: https://www.irtrans.de/download/Docs/2013/Handbuch_LAN_IO_Controller_EN.pdf

## Global Cache GC-100

- PEN: no IANA registration named Global Cache or Global Caché was found in the 2026-12-29 enterprise-numbers file.
- Notes: Grass Valley iControl lists the GC-100 network adapter and describes TCP/IP connections to infrared, serial, relay, and sensor inputs. The fetched iControl page does not list an SNMP plug-in order number for the GC-100. The GC-100 data sheet lists network standards TCP, DHCP, and HTTP. The GC-100 API says commands use TCP port 4998, and serial data uses ports 4999 and above. The unified TCP API documents `getdevices` and related commands on port 4998. The fetched data sheet, API, and iControl page do not mention SNMP.
- Source: https://www.manualsdir.com/manuals/795995/grass-valley-icontrol-supported-devices-v2.html?page=33
- Source: https://www.globalcache.com/files/marketing/datasheet_GC-100.pdf
- Source: https://www.globalcache.com/files/docs/API-GC-100.pdf
- Source: https://www.globalcache.com/files/docs/api-gc-unifiedtcp.pdf

## Vistek V1600 frames

- PEN: 22196. IANA lists Vistek Electronics Ltd.
- Notes: A Snell equivalence note lists Vistek frames V1601 and V1606 beside IQ frames that include an Ethernet/SNMP RollNet gateway. The V1602 getting-started page describes a Cat 5 control network between the panel and the racks. The checked Vistek pages do not print a Vistek MIB or numeric OID. Observium publishes a `V1600D` MIB under enterprise `1.3.6.1.4.1.37950`, and the module header names `vsolution`. That module is a PON switch MIB. Do not classify a Vistek frame from `1.3.6.1.4.1.37950`.
- Source: https://www.iana.org/assignments/enterprise-numbers.txt
- Source: https://www.yumpu.com/en/document/view/26361195/vistek-modular-iq-equivalents-snell
- Source: https://mibs.observium.org/mib/V1600D/

## Snell IQH3B gateway

- PEN: 7995. IANA lists Snell & Wilcox Ltd.
- Notes: The IQH3B/IQH3BQ manual says the gateway SNMP agent is disabled by default. Default read community is `public`. Default write community is `private`. The manual says an SNMP connection controls that 3U box only, and that traps can be sent to up to 8 destinations. The minimum MIB set named for the gateway is `SNELL-WILCOX-SMI.MIB`, `SNELL-WILCOX-TC.MIB`, `SNELL-WILCOX-PRODUCT-REG.MIB`, `SNELL-WILCOX-UNIT.MIB`, `SNELL-WILCOX-GATEWAY-LOGGING.MIB`, and `SNELL-IQH3A-CMD-MIB.MIB`. `SNELL-WILCOX-MODULAR-GATEWAY.MIB` is named when legacy SNMP support is enabled. Card control also needs the card MIB named `SNELL-cardIdName-CMD-MIB.MIB`. The manual pages checked do not print numeric serial or firmware OIDs. GitHub code search for `SNELL-WILCOX-SMI` returned no file. Public pysnmp and Observium paths for `SNELL-WILCOX-UNIT` returned HTTP 404. The MIB files were not committed. The earlier Vega 30 note said the SAM protocol page returned HTTP 500.
- Source: https://dbbroadcast.co.uk/wp-content/uploads/downloads/IQH3B_3U_Enclosure.pdf
- Source: https://www.iana.org/assignments/enterprise-numbers.txt

## T-VIPS CP525

- PEN: 22909. IANA lists T-VIPS AS. The CP525 manual says `VIGW-BASE-MIB` defines the enterprise root `1.3.6.1.4.1.22909`.
- Model OID: pull request #14 stores `VIGW-UNIT-MIB`, which defines `unitProductName` `1.3.6.1.4.1.22909.1.1.1.1`.
- Serial OID: the same stored module defines `unitSerialNumber` `1.3.6.1.4.1.22909.1.1.1.10`. The MIB syntax is Integer32.
- Firmware OID: `unitSoftwareVersion` `1.3.6.1.4.1.22909.1.1.1.11`.
- Other useful OIDs: `unitSoftwareBuildTime` `1.3.6.1.4.1.22909.1.1.1.12`; `unitTemperature` `.1.1.1.13`. The stored base module assigns `vigwTSMux` to `{ vigwProducts 5 }`, which is `1.3.6.1.4.1.22909.3.5`. The CP525 manual pages checked do not print a live sysObjectID sample.
- SNMP versions: the CP525 manual says the agent supports SNMPv2c, accepts SNMPv1 and SNMPv2 messages, and listens on UDP port 161. Both SNMPv1 traps and SNMPv2 notifications are supported.
- Notes: Community strings are configurable in the GUI. The fetched manual pages do not print factory community defaults. DataMiner documents connector defaults `public` and `private` for CP525. Those are connector defaults. Pull request #14 already adds the VIGW MIB files and indexes `unitSerialNumber`, so this branch did not copy those files or add Nevion OID rows. Grass Valley iControl lists T-VIPS TVG-series gateways. The earlier TVG-425 note still has no numeric OID.
- Source: https://www.manualslib.com/manual/3230969/T-Vips-Cp525-Cmux.html?page=239
- Source: https://www.manualslib.com/manual/3230969/T-Vips-Cp525-Cmux.html?page=241
- Source: https://docs.dataminer.services/connector/doc/T-Vips_CP525_Technical.html
- Source: pull request #14 `N/Nevion/VIGW-UNIT-MIB.mib` and `N/Nevion/VIGW-BASE-MIB.mib`

## Alpermann and Velte Rubidium

- PEN: 22629. The Plura RUBIDIUM SNMP manual assigns the sample OID under `.1.3.6.1.4.1.22629.100`.
- Notes: Grass Valley iControl lists plug-in `SNMP — Alpermann+Velte Rubidium`, order `IC-SNMP-091`. The Plura manual says `rubidium.mib` is generated by Rubidium Config and is specific to the installed frames and modules. Default communities are read `public` and write `private`. The sample OID `.1.3.6.1.4.1.22629.100.0.1.4.2.2.1.5.0` includes frame, module, and function indexes, so it is not a fixed discovery identifier. The existing Plura identification row already records the base OID. No public Rubidium MIB file was retrieved.
- Source: https://plurainc.com/files/downloads/timing-solutions/manual/eRUBSNMPmanual.pdf
- Source: https://device.report/m/0af677b649dd3a66e8e77b59169533bc9df794985ecb6a64a88fdb82715d256c

## Crystal Solutions CrystalVision 2000

- PEN: no IANA registration named Crystal Solutions was found. IANA lists 28681 as Crystal Vision Ltd, which is the UK frame vendor already associated with Crystal Vision MIBs. Do not use 28681 for CrystalVision 2000 unless a walk returns that enterprise.
- Notes: Grass Valley iControl lists plug-in `SNMP — CrystalVision 2000`, order `IC-SNMP-021`. The guide describes CrystalVision 2000 as a network management system for satellite uplink and downlink equipment. Configurable plug-in parameters include `pollInterval`, default 20 seconds, `retries`, default 1, `timeout`, `uniqueID`, and `readCommunity`. The checked guide pages name bitfield alarms and do not print a MIB filename or numeric OID. No public CrystalVision 2000 MIB was found.
- Source: https://www.manualsdir.com/manuals/795995/grass-valley-icontrol-supported-devices-v2.html?page=24

## CETC DAL3100

- PEN: no source checked assigned a CETC enterprise number to the DAL3100. IANA lists CETC institute registrations including 44416 and 50967. Those numbers were not used here.
- Notes: The iControl supported-device guide lists plug-in `SNMP — CETC DAL3100`, order `IC-SNMP-256`, for the DAL3100 2x1 audio switch. The guide names poll points `myCard1ALevelStatus`, `myCard1BLevelStatus`, `myCard1CurrentChannel`, `myCard1SwitchMode`, `myCard1Alarm`, `myCard1LevelThreshold`, `myCard1SwitchDelay`, `myCard1SwitchControl`, `myCard1ConnectStatus`, `myCard1BPriorA6dB`, `myCard1BPriorA12dB`, `myPowerAStatus`, `myPowerBStatus`, and `commStatus`. Numeric OIDs were not printed. The `SAEUROPE-DCM-MIB` and `SAEUROPE-ADMINISTRATION-MIB` filenames in the same guide belong to the Cisco DCM section. They were not treated as DAL3100 MIBs.
- Source: https://device.report/m/9d6b22a8335d56b020b08d3978cf21dcc229cb49fd2223a2d39f24789d8dd45e.pdf

## Statmon Axess

- PEN: no IANA registration named Statmon was found in the 2026-12-29 enterprise-numbers file.
- Notes: Grass Valley iControl lists plug-in `SNMP — Statmon Axess`, order `IC-SNMP-141`, added in iControl 4.30. The Axess product page describes a management application with an integrated MIB browser and SNMP plug-ins for other devices. The checked pages do not publish an Axess device MIB or a numeric OID. Axess is an SNMP manager. Discovery should classify the managed transmitter or facility device from that device's own agent.
- Source: https://www.manualsdir.com/manuals/795995/grass-valley-icontrol-supported-devices-v2.html?page=75
- Source: https://www.statmon.com/axess/

## Logic Innovations

- PEN: 4290. IANA lists Logic Innovations, Inc. The OID repository notes that `logici.com` stopped responding in March 2021.
- Notes: The RS-1100 product note says the transfer switch supports Ethernet SNMP remote management. The checked note does not print a MIB filename or numeric OID. A public MIB-browser listing titled `USR-TRAP-MIB` is labeled Logic Innovations and prints trap numbers under `1.3.6.1.4.1.4290`, while the same listing prints root name `usr` at `1.3.6.1.4.1.429`. That listing is internally inconsistent, and the MIB file was not retrieved, so those trap OIDs were not indexed. Enterprise root `1.3.6.1.4.1.4290` is indexed in `OID/L/Logic Innovations/OIDS.csv`.
- Source: https://oid-base.com/get/1.3.6.1.4.1.4290
- Source: https://www.digisat.org/logic-innovations-rs-1100-broadband-redundancy-transfer-switch

## International Datacasting SuperFlex

- PEN: 3602. IANA lists International Datacasting Corporation.
- Notes: The SuperFlex SRA2100 manual says the receiver is SNMP manageable with the relevant portions of MIB-II and an IDC enterprise MIB. The manual says the enterprise MIB details are in a separate IDC application note available from customer service. That application note was not retrieved. Terminal commands include `SetSNMPConfig` and `ResetSNMPConfig`. The fetched manual text does not print a factory community or a numeric enterprise OID. NVD advisory CVE-2026-28775 says the SFX2100 deployment provisions the `private` community with read/write access by default. That advisory is not the vendor manual. Enterprise root `1.3.6.1.4.1.3602` is indexed in `OID/I/International Datacasting/OIDS.csv`.
- Source: https://www.manualslib.com/manual/928554/International-Datacasting-Superflex-Sra2100-Series.html
- Source: https://nvd.nist.gov/vuln/detail/cve-2026-28775
- Source: https://www.iana.org/assignments/enterprise-numbers.txt

## Fairlight

- PEN: no IANA registration named Fairlight was found in the 2026-12-29 enterprise-numbers file.
- Notes: Public searches for a Fairlight console MIB or numeric OID did not find a vendor MIB. Fairlight product pages checked in this pass do not publish an SNMP guide. No Fairlight identification OID was recorded.
- Source: https://www.iana.org/assignments/enterprise-numbers.txt
