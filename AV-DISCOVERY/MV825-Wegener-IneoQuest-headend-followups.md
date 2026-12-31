# MV-825, Wegener, IneoQuest, and remaining headend follow-ups

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are recorded only when a checked source published them. Pull request #14 head `2310d395` was current at the start of this pass. That commit changes Nevion, Arris, Motorola, General Instrument, and Harris MIB and OID files, so this branch did not modify those files. PESA and the earlier intercom, router, optical, and facility notes were already on the remote branch in `66772dc9`.

## Grass Valley MV-825-RTR router

- PEN: 6419. The printed `PROBEL-COMMON.mib` listing assigns `probelLtd` to `{ enterprises 6419 }`. Do not classify this router from Grass Valley PEN 4947.
- Serial OID: `versionSerialNumber` `1.3.6.1.4.1.6419.1.1.6.1.1.32`. The listing assigns `mv825Router` to `{ probelProducts 6 }`, `routerStatus` to `{ mv825Router 1 }`, `statusVersion` to `{ routerStatus 1 }`, and `versionSerialNumber` to `{ statusVersion 32 }`.
- Firmware OID: `versionApplication` `1.3.6.1.4.1.6419.1.1.6.1.1.1` is described as the application version. `versionFirmwareRevZ` is `1.3.6.1.4.1.6419.1.1.6.1.1.24`.
- MAC OID: `versionMacAddress` `1.3.6.1.4.1.6419.1.1.6.1.1.31`. `versionMacAddress2` is `1.3.6.1.4.1.6419.1.1.6.1.1.33`.
- Other useful OIDs: `versionName` `.1.1.2`; `statusPSU1` `1.3.6.1.4.1.6419.1.1.6.1.3.1`; `statusTemperature` `.1.4`; `crosspointTemperature` `.1.5`.
- SNMP versions: the manual says the router MIB uses SNMP V2 format.
- Notes: The MV-825-RTR user manual Issue 1 Revision 3 prints listings of `PROBEL-COMMON.mib` and `MV-825-RTR.mib`. The printed listing is not a complete compilable module: several SYNTAX lines are collapsed, and the module header uses `MV825Router DEFINITIONS ::= BEGIN` rather than a full SMIv2 file. The MIB files were not committed. The rear-label unit serial is not the licensing serial. The manual says licensing uses the main PCB serial shown on the multiviewer System-Setup screen. SNMP communities for Get, Set, and traps are configurable objects. The checked listing does not print factory community defaults. The multiviewer half of the unit uses a separate `Multiviewer.mib`.
- Source: https://wwwapps.grassvalley.com/docs/Manuals/multiviewers/mv-825-rtr/MV-825-RTR_User_Manual_Iss1_Rev3.pdf

## Grass Valley MV-8 Series multiviewer

- PEN: the MV-8 manual says the multiviewer requires `PROBEL-COMMON.mib` and `Multiviewer.mib`. The checked manual text does not print the numeric product node.
- Notes: The MV-8 Series Core manual says the multiviewer supports SNMP and can send traps to up to 8 managers. `mvStatus` includes the serial number in the MIB tree figure description, but the checked text does not print a numeric serial OID. Grass Valley Customer Support supplies the MIB files. No public `Multiviewer.mib` was retrieved. Do not reuse the MV-825 router serial OID for the multiviewer agent.
- Source: https://manualzz.com/doc/65927177/grass-valley-mv-8-series-core-user-manual

## Wegener iPump 6420 and DTV7xx

- PEN: 18137. IANA lists Wegener Communications, Inc. The printed root MIB assigns `wegener` to `{ enterprises 18137 }`.
- Model OID: `modelNum` `1.3.6.1.4.1.18137.4.1.9`.
- Serial OID: `serialNo` `1.3.6.1.4.1.18137.4.1.1`. The printed listing gives SYNTAX INTEGER for this object.
- Firmware OID: `softwareVersion` `1.3.6.1.4.1.18137.4.1.2`. `backupsoftwareVersion` is `.4.1.3`. `uswVersion` is `.4.1.17`.
- Other useful OIDs: `unitLabel` `1.3.6.1.4.1.18137.4.1.6`; `internTemp` `.4.1.8`; `localControlStatus` `.4.1.5`. The root listing assigns `cable` to `{ wegener 1 }`, `dtv7xx` to `{ cable 1 }`, `pcmiData` to `{ wegener 4 }`, and `unitGroup` to `{ pcmiData 1 }`. The comment on the unit group says indexes: 0. The fetched pages do not print objects `{ unitGroup 4 }` or `{ unitGroup 7 }`.
- Notes: The iPump 6420 manual says SNMP variables are available for query only. The community string is set at the factory. The fetched pages do not print the factory community value. The printed MIB listing is incomplete and the HTML extraction drops some IMPORTS punctuation, so the MIB files were not committed. Objects with a printed parent assignment are indexed in `OID/W/Wegener Communications/OIDS.csv`. The DTV720 entry in the Grass Valley supported-device guide names HOST-RESOURCES-MIB and a Wegener MIB and does not print numeric OIDs.
- Source: https://manualsdump.com/en/manuals/wegener_communications-6420model/182961/117
- Source: https://manualsdump.com/en/manuals/wegener_communications-6420model/182961/118
- Source: https://manualsdump.com/en/manuals/wegener_communications-6420model/182961/119
- Source: https://oid-base.com/get/1.3.6.1.4.1.18137

## IneoQuest IQMediaMonitor and Singulus G1-T

- PEN: 15181. IANA lists IneoQuest Technologies Inc.
- Notes: The IQMediaMonitor Series M1 and Singulus G1-T hardware guide says the latest MIB is available from IneoQuest Technologies. Default Get community is `public` and default Set community is `private`. The guide says those names are user-defined. Media Delivery Index values are displayed in microseconds. The guide names `clearLogTable` in the `ioqFmAlmLog` branch and does not print a numeric OID. Serial numbers are shown on the factory management web pages. The checked guide does not print a serial OID. The draft `MEDIA-MONITOR-MIB` extracted from `draft-welch-mdi-02` assigns the module to `{ xxxx }` and fails `smilint`, so it was not committed. DataMiner iVMS ASM uses SNMP port 8001 as a connector setting. That port was not printed as a factory default in the hardware guide checked here.
- Source: https://manualzz.com/doc/28805895/ineoquest-iqmediamonitor-series-m1--singulus-g1-t-network...
- Source: https://www.icir.org/fenner/mibs/htmllint/MEDIA-MONITOR-MIB.html
- Source: https://docs.dataminer.services/connector/doc/IneoQuest_iVMS_ASM.html

## NTT Electronics HVD6100

- PEN: 3930. IANA lists NTT Electronics Corporation.
- SNMP versions: the SatService driver page says the device accepts SNMP. The 2009 product release names SNMP 2.0 and HTTP.
- Notes: The SatService NTT-HVD6100 driver uses SNMP port 161 when the port is omitted. The driver page says factory defaults are `public` for the read community and `private` for the write community. The driver reads model, version, and serial values and does not print the numeric OIDs. No public HVD6100 MIB was found.
- Source: https://satservicegmbh.de/files/satnms/doc/MNC/manual/device-driver-descriptions-ntt-hvd6100.html
- Source: https://www.ntt-innovative-devices.com/en/news/2009/03/hvd6100.html

## Screen Subtitling Polistream

- PEN: 1852. IANA lists Screen Subtitling Systems Ltd.
- Notes: Grass Valley iControl lists plug-in `SNMP — Screen Subtitling`, order `IC-SNMP-137`, for the Polistream subtitling product family. The checked guide pages do not print a MIB filename or numeric OID. No public Polistream MIB was found. BroadStream now publishes Polistream product pages. Those pages were not used as an SNMP source.
- Source: https://www.manualsdir.com/manuals/795995/grass-valley-icontrol-supported-devices-v2.html?page=72

## SkyStream EMR-5000

- PEN: 3511. IANA lists SkyStream, Inc.
- Notes: The EMR-5000 user guide says the receiver supports SNMP management. The CLI configures MIB-II system contact and location, a community with read-only or read-write access, and trap destinations. The CLI example types community `Public`. That sentence is an example, not a confirmed factory default. The guide does not print a private MIB filename or numeric OID. A later public note said SkyStream Eb/No and signal-strength OIDs were not published. No public SkyStream MIB was found.
- Source: https://studylib.net/doc/8232983/emr-5000%E2%84%A2-user-s-guide

## ASC Signal APC400 and NGC-IDU

- PEN: 49539. IANA lists Communications & Power Industries, ASC Signal Division. Do not use PEN 4063, which is ASC Technologies AG.
- SNMP versions: the APC400 manual says the controller implements SNMP versions 1 and 2c and does not support SNMP v3. SNMP is enabled by default. The agent does not start until SNMP parameters are configured, and a restart is required after those parameters change.
- Notes: The NGC-IDU manual says the enterprise MIB is available to qualified customers and that the IDU MIB is largely common with the APC400. NGC-IDU default communities printed in that manual are read `public`, write `private`, and trap `public`. The NGC manual names object `acs4000LocalRemote.1` and does not print its numeric OID. The APC400 pages checked here do not print community defaults. DataMiner polls APC400 over SNMP port 161 and shows serial number on the general page. The connector example communities `public` and `private` are connector examples. No public ASC Signal MIB was retrieved.
- Source: https://sky-brokers.com/wp-content/uploads/2024/04/Operations-Manual-ASC-Signal-APC400-Antenna-Control-Unit.pdf
- Source: https://sky-brokers.com/wp-content/uploads/2022/05/Operations-Manual-ASC-Signal-NGC-IDU-Antenna-Control-System.pdf
- Source: https://docs.dataminer.services/connector/doc/ASC_Signal_APC400.html

## Nevion TVG-425

- PEN: 8768 and 13130 are the Nevion registrations already recorded. Pull request #14 updates Nevion MIB and OID files, so this branch did not change those files.
- Notes: The SatService Nevion-TVG425 driver uses SNMP. If the port is omitted, the driver uses port 161. If both community names are missing, the driver uses `public` for read and write. That is a driver default, not a confirmed TVG-425 factory default. The driver reads `info.serial`, `info.productName`, and `info.version` and does not print numeric OIDs. The Grass Valley supported-device guide lists T-VIPS TVG-series gateways. No TVG-425 numeric OID was added here.
- Source: https://satservicegmbh.de/files/satnms/doc/MNC/manual/device-driver-descriptions-nevion-tvg425.html

## RGB Networks and Imagine Selenio BNP

- PEN: 19601. The existing RGB Networks row remains the catalog entry.
- Notes: The Selenio BNP user guide release 3.7.1 says SNMP MIB files are available from the BNP home page. Read and write community strings are changed in Element Manager, and the guide does not print factory community defaults. The chassis tab shows chassis serial number and says that serial is the same as the 100-BaseT port MAC address. The guide does not print the SNMP OID for that serial. No public BNP MIB file was retrieved in this pass.
- Source: https://infiniumnet.com/PublicDocs/RGB%20Networks/BNP%20Docs/selenio_bnp_user_guide_3.7.1_20151218.pdf

## BigBand BMR1200

- PEN: 6387. IANA lists Big Band Networks, Ltd.
- Notes: Grass Valley iControl lists plug-in `SNMP — BigBand BMR1200`, order `IC-SNMP-153`. The 2019 supported-device guide lists the BMR1200 under Arris and describes it as formerly BigBand BMR1200. The checked guide text does not print a BMR1200 MIB filename, community, or numeric OID. No public BMR1200 MIB was found. Do not use General Instrument PEN 1166 for this router. A public APEX-MIB listing places APEX objects under `1.3.6.1.4.1.1166.1.31`. Pull request #14 already updates General Instrument, Motorola, and Arris OID files, so those files were not changed.
- Source: https://device.report/m/0af677b649dd3a66e8e77b59169533bc9df794985ecb6a64a88fdb82715d256c

## Quest Controls TELSEC MINI

- PEN: 11476. IANA lists Quest Controls, Inc.
- Other useful OIDs: the TELSEC MINI user guide prints trap OIDs `11476.100.0.5` `alarmCritical`, `.0.4` `alarmMajor`, `.0.3` `alarmMinor`, `.0.2` `alarmInfo`, and `.0.1` `alarmClear`. Trap varbinds printed in the same table include `notifyProduct` `11476.100.1.3`, `notifyName` `.1.7`, and `notifySiteId` `.1.10`. The guide prints those numbers without the `1.3.6.1.4.1` prefix. The OID index stores the expanded enterprise form.
- SNMP versions: traps or informs in v1 or v2c.
- Notes: Incoming SNMP port defaults to 161. Outgoing trap port defaults to 162. Setting the incoming port to 0 disables SNMP queries. One community variable is used for both gets and sets. The guide does not print a factory community value. The guide says to contact Quest Controls for `alarmMIB` and `miniMIB`. Those files were not retrieved.
- Source: https://questcontrols.com/wp-content/manuals/TELSEC_MINI_Manual_Rev1p1_031111.pdf

## Discovery use

Classify an MV-825-RTR router from PEN 6419 together with a walk of `versionSerialNumber` `1.3.6.1.4.1.6419.1.1.6.1.1.32`. Do not apply that serial OID to the MV-8 multiviewer agent. Classify a Wegener iPump from `modelNum` and `serialNo` under `1.3.6.1.4.1.18137.4.1` only after a walk confirms that tree. Do not classify IneoQuest, NTT HVD6100, Polistream, SkyStream, ASC Signal, TVG-425, BNP, or BMR1200 from a sysObjectID that the checked sources did not print. Use the TELSEC trap OIDs for alarm reception, and confirm the expanded enterprise prefix on a live trap before building a Discovery classifier.
