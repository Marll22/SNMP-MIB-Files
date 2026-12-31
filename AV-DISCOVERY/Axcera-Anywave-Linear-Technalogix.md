# Axcera, Anywave, Linear, Technalogix, and antenna follow-ups

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are from stored modules, pull request #14 OID indexes, LibreNMS test recordings, published manuals, and `snmptranslate` where noted. Pull request #14 already stores Technalogix, Linear Equipamentos, Broadcast Devices, and PacketLight files, so this branch does not change those files.

## Axcera Innovator transmitters

- PEN: 31472. IANA lists Axcera Inc.
- Notes: Innovator CHVB, CX, CXB, and CU manuals say the optional Ethernet Controller implements SNMP version 2 and a MIB that defines the transmitter parameters. The CHVB kit is part 1313079. The manuals name trap destinations `site_trap_adr1` and `site_trap_adr2`. Reading uses community `public`. Setting uses community `private`. DHCP is not implemented. Traps are sent when a fault is added or cleared, and when operate/standby status changes. The manuals do not print numeric OIDs or a MIB filename. No public Axcera MIB file was found.
- Source: https://www.manualslib.com/manual/1278681/Axcera-Chv400btd.html?page=51
- Source: https://usermanual.wiki/UBS-Axcera/CHV4TD-1724136.pdf
- Source: https://oid-base.com/get/1.3.6.1.4.1.31472

## Anywave Granite MHPTV and ANY1022

- PEN: 51697. IANA lists Anywave Communication Technologies INC.
- Notes: The Granite MHPTV brochure lists remote monitoring and control by web browser and SNMP. DataMiner MHPTV and MHPTV CTL-M connectors use SNMP and default get community `public`. The CTL-M connector also lists set community `private`. The PA-8D-C-FA connector lists port 161 and communities `public` and `private`, and says SNMP writes are ignored while the amplifier is in Local mode. The ANY1022 operational manual says the receiver supports SNMP v2 and v3, can send SNMP traps, and offers the SNMP MIB file from the receiver Downloads menu. Default receiver IP is 192.168.254.254. No numeric Anywave OID or public MIB file was retrieved.
- Source: https://anywavecom.net/wp-content/uploads/2025/03/Anywave-MHPTV-Granite-Series-Transmitters-Product-Brochure-1-25.pdf
- Source: https://docs.dataminer.services/connector/doc/Anywave_MHPTV_Technical.html
- Source: https://docs.dataminer.services/connector/doc/Anywave_MHPTV_CTL-M_Technical.html
- Source: https://docs.dataminer.services/connector/doc/Anywave_PA-8D-C-FA.html
- Source: https://anywavecom.net/wp-content/uploads/2018/06/ANY1022Rx_omanual_rev_1.1_web.pdf

## Linear Industries AT7200 and Linear Equipamentos PEN 25026

- PEN: 25026. IANA lists Linear Equipamentos Eletrônicos S.A.
- Notes: The AT7200 owner manual, branded Linear Industries Incorporation, lists Ethernet SNMP and names the SNMP interface PCB CIM3453 in master control unit 4459. The manual does not print numeric OIDs or a MIB filename. Pull request #14 already indexes web-documented OIDs under 25026 from Zabbix templates for Hitachi EC7X0LP, EC704MP, and EC708HP-BB transmitters. Those templates place System Model at `1.3.6.1.4.1.25026.13.1.1.1.0` and Software Version at `1.3.6.1.4.1.25026.13.1.1.3.0`. Do not assume the AT7200 uses that same Hitachi tree until a walk confirms it. Linear Acoustic uses PEN 28660 and is a different registrant.
- Source: https://device.report/m/4ec182e0e5efb3a09aab7ec84331c0e8574e1605b497d607c681be3b2320c8bd.pdf
- Source: https://oid-base.com/get/1.3.6.1.4.1.25026
- Source: https://github.com/Marll22/SNMP-MIB-Files/blob/cursor/add-qnap-public-mibs-25d4/OID/L/Linear%20Equipamentos%20Eletr%C3%B4nicos/OIDS.csv

## Technalogix TAUD-100 and TAUD-1000

- PEN: 33702
- Notes: The TAUD-100 and TAUD-1000 manuals describe the Adrenaline control system SNMP interface and `Technalogix.mib`. Default communities printed in the manuals are READ `public` and WRITE `private`. Trap setup uses port 162. The manuals list read-only dip switch, pallet supply voltage, temperature, 12V current, and 48V current, plus an 8-bit error trap. The existing Technalogix row records FM transmitter model `1.3.6.1.4.1.33702.4.2.14` and serial `1.3.6.1.4.1.33702.4.2.13` from the pull request #14 MIB, whose product node is named `fmtransmitter`. The TAUD manuals do not print those numeric OIDs. Confirm a live walk before applying the FM serial and model OIDs to a TAUD UHF transmitter. `snmptranslate` of the pull request #14 module resolved serial and model, and also reported undefined objects `current48`, `softReset`, `remotePortFWDOut`, and `remotePortRFLOut`.
- Source: https://www.manualslib.com/manual/1548394/Technalogix-Taud-100.html
- Source: https://www.manualslib.com/manual/3316206/Technalogix-Taud-1000.html

## RF Industries Antenna System Monitor

- PEN: 32327. IANA lists RF Industries.
- Notes: The ASM SNMP service bulletin documents SNMPv1 and SNMPv2c on firmware baseline 2.85 and later. Published files are `RF-INDUSTRIES-MIB.txt` and `RFI-AXM-ALARM-MIB.txt`. The downloaded root module resolves `rfIndustries` to `1.3.6.1.4.1.32327`, `rfiAxMProduct` to `1.3.6.1.4.1.32327.2.2.2`, and `rfiSVProduct` to `1.3.6.1.4.1.32327.2.2.4`. The root module redefines `sysDescr`, `sysObjectID`, and `sysName`, so it was not committed as a `.mib` file. The alarm MIB download URL was not retrieved. The bulletin prints trap objects `axmAlarmCustName` `1.3.6.1.4.1.32327.2.2.2.1.2.1`, `axmAlarmSiteName` `.1.2.2`, and `axmAlarmType` `.1.2.3`. Tx channel forward power is `1.3.6.1.4.1.32327.2.2.2.1.3.1.1.1.4`, in tenths of dBm. Tx VSWR is `.1.3.1.1.1.6`, in hundredths.
- Source: https://www.rfiamericas.com/wp-content/uploads/2017/11/Service-Bulletin-ASM-SNMP.pdf
- Source: https://www.rfiamericas.com/wp-content/uploads/2025/07/RF-INDUSTRIES-MIB.txt

## Dielectric Dual Switch Controller and RFHawkeye

- PEN: 62013. IANA lists Dielectric, LLC.
- Notes: The Dual Switch Controller manual says the unit supports SNMPv1 and SNMPv2c on port 161. Default communities are read `public` and write `private`. The MIB downloads from the SNMP configuration tab. Named objects include `sw1PositionStatus`, `sw2PositionStatus`, `operatingMode`, and load-interlock traps. The manual does not print numeric OIDs. If DHCP fails, the default IP is 192.168.0.100. The RFHawkeye spec sheet says the transmission-line monitor is SNMP-enabled and does not publish a MIB.
- Source: https://www.dielectric.com/wp-content/uploads/2015/11/Dual-Switch-Controller-Jan-22-2020-2.0.pdf
- Source: https://www.dielectric.com/wp-content/uploads/2021/06/Features-and-specs-2021-RF-Hawkeye-Spec-Sheet-06-11-1-1.pdf

## Broadcast Devices DPS-100D and SCA-200

- PEN: 37691
- Serial OID: DPS-100D `serialNumber` `1.3.6.1.4.1.37691.2.2.1.1.1.1.10`, resolved with `snmptranslate` from the pull request #14 module. SCA-200 `scaSerialNumber` `1.3.6.1.4.1.37691.2.2.2.3.1.3` is listed in the pull request #14 OID index.
- Firmware OID: DPS-100D `fwVersion` `1.3.6.1.4.1.37691.2.2.1.1.1.1.9`. SCA-200 `scaFirmwareVersion` `1.3.6.1.4.1.37691.2.2.2.3.1.2`. PAS-200 `pasFirmwareVersion` `1.3.6.1.4.1.37691.2.2.2.2.1.2`.
- Notes: Pull request #14 already stores the BDI MIB files. The stored `BDI-SCA-200-MIB.mib` copy begins with module name `BDI-PAS-PROD-W-ENT-MIB`, so `snmptranslate` could not load it by the filename module. Product registration `bdiDPS100DProductReg` is `1.3.6.1.4.1.37691.2.1.1.1.1`. No live sysObjectID recording was found.
- Source: https://github.com/Marll22/SNMP-MIB-Files/blob/cursor/add-qnap-public-mibs-25d4/OID/B/Broadcast%20Devices%20Inc/OIDS.csv

## PacketLight PL-1000E, PL-1000IL, and PL-2000M

- PEN: 4515
- sysObjectID: LibreNMS recordings show PL-1000E `1.3.6.1.4.1.4515.100.1.1000.2`, PL-1000IL `1.3.6.1.4.1.4515.100.1.1000.7`, and PL-2000M `1.3.6.1.4.1.4515.100.1.2500.1`. The stored `SL-NE-MIB` resolves `pl1000e` to `.1000.2` and `pl2000` to `.2000.1`. The stored module does not define `pl1000il` or the `.2500.1` PL-2000M value. Classify PL-2000M from the recorded sysObjectID, and keep the stored `pl2000` node as a separate MIB assignment.
- Serial and firmware: existing PacketLight row already records `slEntPhysicalSerialNum` `1.3.6.1.4.1.4515.1.3.6.1.1.1.7.0` and `slEntPhysicalFirmwareRev` `.1.5.0`.
- Notes: Pull request #14 updates PacketLight files, so this branch does not change them. `SL-ENTITY-MIB` is stored on pull request #14 under Smartoptics.
- Source: https://github.com/librenms/librenms/blob/master/tests/snmpsim/packetlight_pl-1000il.snmprec
- Source: https://github.com/librenms/librenms/blob/master/tests/snmpsim/packetlight_pl2000.snmprec
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/packetlight.yaml

## Rohill TetraNode, Jampro, Yellowtec PUC, Optocore, and NEC SpectralWave

- Rohill PEN: 8034. The TetraNode base-station manual says alarms are available by Ethernet/SNMP on request. No public Rohill MIB or numeric OID was found.
- Jampro: catalog pages checked do not mention SNMP or publish a MIB. No Jampro enterprise number was found in the local IANA list.
- Yellowtec PUC and PUC2: manuals describe USB audio interfaces. The checked manuals do not mention SNMP.
- Optocore and BroaMan: the MUX22 manual describes control through Optocore Control. The checked manual text does not mention SNMP or a MIB.
- NEC SpectralWave DW4200: the brochure lists SNMP, web management, or NMS. No SpectralWave sysObjectID or public DWDM MIB was found. The public NEC-MIB under `1.3.6.1.4.1.119.2.3.14` is an ATM switch module and is not a SpectralWave identifier.
- Source: https://manuals.plus/m/4b46b5926bffaa9bde8c79152eeca941bc16147dc0b369da39de576ba4a8ba9e
- Source: https://jampro.com/jampro-fm-tv-catalogs/
- Source: https://www.yellowtec.com/fileadmin/user_upload/PUC/downloads/PUC2_manual.pdf
- Source: https://broadcastmanufactur.com/wp-content/uploads/2024/07/MUX22_BroaMan_Manual-1.pdf
- Source: https://sa.nec.com/en_SA/en/global/solutions/nsp/opt/dwdm/brochures/DW4200_issue3.2_DEC2006.pdf

## ServiceNow use

Classify PacketLight from the recorded sysObjectIDs and the existing serial OID. Classify Broadcast Devices DPS-100D from PEN 37691 plus the DPS serial and firmware OIDs after a walk confirms the product. Do not classify Axcera, Anywave, Linear AT7200, Dielectric, or Rohill from a private sysObjectID until a MIB or a recorded walk is available. Keep Linear Acoustic PEN 28660 separate from Linear Equipamentos PEN 25026.
