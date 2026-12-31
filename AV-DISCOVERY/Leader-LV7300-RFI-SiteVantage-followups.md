# Leader LV7300, RF Industries Site Vantage, and Elecard CodecWorks follow-ups

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are recorded only where a checked source published them. Pull request #14 head `37732e4f` was current before this commit. That branch modifies `OID/L/Leader Electronics/OIDS.csv`, so this branch did not change the Leader OID index. The Junger and Triveni notes were already on the remote branch in `bcfab60b`.

## Leader LV5300, LV5350, and LV7300

- PEN: 20111, LEADER ELECTRONICS CORP.
- sysObjectID: the manual lists standard MIB-II `sysObjectID` as supported and does not print the returned value.
- Firmware OID: `l40sysInfoFirmware` is `l40sysInfoTBL.1`. The printed tree is `leader(20111).lv5300(40).lv5300ST1(1).l40systemTBL(2)`, and `l40sysInfoTBL` is `l40systemTBL.6`, so the firmware object is `1.3.6.1.4.1.20111.40.1.2.6.1`. The manual does not print a chassis serial OID. The serial number is printed on the rear label.
- Other useful OIDs: trap manager 1 is `1.3.6.1.4.1.leader(20111).lv5300(40).lv5300ST1(1).l40trapTBL(9).l40trapIpTBL(1).l40trapIp1TBL(1).l40trapManagerIp1(1).0`, numeric `1.3.6.1.4.1.20111.40.1.9.1.1.1.0`. The manual says that on the LV5350 or LV7300, `lv5300` names are read as `lv5350` or `lv7300`. The subtree number stays 40.
- SNMP versions: SNMPv2.
- Notes: Default communities printed in the manual are read `LDRUser`, write `LDRAdm`, and trap `LDRUser`. The trap community cannot be changed. The enterprise MIB file is `lv5300.my`, `lv5350.my`, or `lv7300.my`. It is saved from the instrument to USB with MIB FILE COPY, or retrieved by FTP. No public copy of those MIB files was found. The Leader OID index was not updated because PR #14 already modifies that file. A third-party control page lists firmware at `1.3.6.1.4.1.20111.40.2.6.1.0`, which omits `lv5300ST1(1)`. Use the manual tree, not that shortened path.
- Source: https://www.leader.co.jp/uploads/2023/11/lv5300a_5350_7300_e.pdf
- Source: https://leaderphabrix.com/SoftwareDownloads/Leader/lv5300a_5350_7300_e_v28_fw87.pdf

## RF Industries Site Vantage

- PEN: 32327. IANA lists RF Industries. The downloaded root module assigns `rfIndustries` to `{ enterprises 32327 }` and `rfiSVProduct` to `1.3.6.1.4.1.32327.2.2.4`.
- Firmware OID: `swVersion` `1.3.6.1.4.1.32327.2.2.4.1.3.1.2`. Hardware version is `hwVersion` `1.3.6.1.4.1.32327.2.2.4.1.3.1.3`.
- Serial OID: the Site Vantage MIB defines expansion-module serial `expModuleSamSerialNum` `1.3.6.1.4.1.32327.2.2.4.1.1.12.1.1.2`. That object is the SAM serial, not a chassis serial. No chassis serial object was found in the downloaded MIB.
- Other useful OIDs: `svMIB` `1.3.6.1.4.1.32327.2.2.4.1`. Tx forward power column `txChannelFwdPwr` `1.3.6.1.4.1.32327.2.2.4.1.1.1.1.1.7`, in tenths of dBm. Tx VSWR column `txChannelVswr` `1.3.6.1.4.1.32327.2.2.4.1.1.1.1.1.9`. Trap `txChannelAlarmEvent` `1.3.6.1.4.1.32327.2.2.4.1.2.1`.
- SNMP versions: the V1.2 user manual says Site Vantage supports SNMPv1, SNMPv2c, and SNMPv3, with GET and trap or inform.
- Notes: The community string is entered when an SNMP destination is added. The checked manual does not print a factory community. SNMP GET uses a configurable listener port. The default ETH1 address is `192.168.1.200`. `RF-INDUSTRIES-MIB` and `RFI-SV-MIB` compiled with mibdump, and snmptranslate resolved `swVersion`. `smilint -l 3` reported no level-3 errors. The root module redefines `sysDescr`, `sysObjectID`, and `sysName`, so neither file was committed as a `.mib`. Numeric objects are indexed in `OID/R/RF Industries/OIDS.csv`.
- Source: https://www.rfiamericas.com/wp-content/uploads/2025/07/RF-INDUSTRIES-MIB.txt
- Source: https://www.rfiamericas.com/wp-content/uploads/2025/11/RFI-SV-MIB.txt
- Source: https://www.rfiamericas.com/wp-content/uploads/2026/01/SiteVantage-Users-Manual-V1.2.pdf

## RF Industries RMC and TTA

- PEN: 32327. The root module assigns `rfiRMCProduct` to `1.3.6.1.4.1.32327.2.2.3`.
- Model OID: the RMC SNMP bulletin prints `rmcAlarmModel` `.1.3.6.1.4.1.32327.2.2.3.1.2.9`. Value 1 is RMC01 and value 3 is RMC03.
- Other useful OIDs: trap varbinds `rmcAlarmCustName` `.1.3.6.1.4.1.32327.2.2.3.1.2.1` and `rmcAlarmSiteName` `.1.3.6.1.4.1.32327.2.2.3.1.2.2`. The printed trap OID is `.1.3.6.1.4.1.32327.2.2.3.1.6.0.1`.
- SNMP versions: SNMPv2c on RMC/TTA baseline 1.5 firmware.
- Notes: The product page lists `RFI-RMC-ALARM-MIB`. Guessed download URLs under `wp-content/uploads` returned HTTP 404, and the Motorola MIB page did not expose a file link. The bulletin OIDs are indexed as web-documented rows. The ASM alarm MIB `RFI-AXM-ALARM-MIB.txt` was also not retrieved. The 2025/07 and 2017/11 Americas URLs returned HTTP 404. `https://www.rfiwireless.com.au/files/RFI-AXM-ALARM-MIB.txt` returned an HTML shop page.
- Source: https://www.rfiamericas.com/wp-content/uploads/2018/01/Service-Bulletin-RMC-SNMP.pdf
- Source: https://www.rfiamericas.com/product/tower-top-amplifier-system-896-902mhz-tta-only/

## Elecard CodecWorks MIB recheck

- PEN: 50126.
- Notes: The public CodecWorks MIB URL still returns a file whose revision text mentions 17 February 2025 and 30 April 2026. The April 2026 revision adds `codecWorksChannelInputs`, `codecWorksChannelOutputs`, `codecWorksChannelErrors`, and `codecWorksChannelStartTime` as channel columns 13 through 16. The channel table column prefix already indexed is `1.3.6.1.4.1.50126.3.0.7.1`, so those columns are `.13` through `.16`. The file still fails `smilint`: a DESCRIPTION is not introduced by REVISION, and the channel SEQUENCE is missing a comma. The MIB was not committed. The new columns were added to `OID/E/Elecard/OIDS.csv` as web-documented rows.
- Source: https://codecworks.elecard.online/doc/user-guide/en/_downloads/5971d741abba9cc93e05edcdcb475460/ELECARD-CODECWORKS-MIB.txt

## ATCi

- PEN: no IANA registration named ATCi or Antenna Technology Communications was found in the enterprise-numbers file used by this repository.
- Notes: ATCi publishes Simulsat antenna products. The checked product pages do not mention SNMP, and no public ATCi MIB was found.
- Source: https://atci.com/products/simulsat-5b.html
