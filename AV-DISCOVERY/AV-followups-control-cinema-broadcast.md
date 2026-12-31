# Control, cinema, display, and broadcast follow-ups

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources. Empty fields mean the checked source did not publish that value.

## Chief

- Notes: CM2C40 installation instructions document RS-485 serial control. SNMP is not listed. ChiefNET is a different product and was not treated as Chief Manufacturing.
- Source: https://www.manualsdir.com/manuals/326361/chief-cm2c40.html?page=19

## Da-Lite

- Notes: The IP motor ethernet adapter uses TCP port 10001 and RS-232 commands. The Screen Controller uses TCP/IP, HTTPS, and RS-232. SNMP is not listed in the manuals checked.
- Source: https://www.legrandav.com/-/media/images/dalite/product/series/resources/accessories/01_controloptions/rs232-ethernet-kit-inst.ashx

## Zoom

- PEN: 57731
- Notes: Zoom Rooms automation uses the ZR-CSAPI SSH interface. Zoom Node supports SNMPv2c and SNMPv3. The support article names `ZOOM-NODE-SNMP-MIB` objects and says the MIB downloads from the Zoom portal after SNMP credentials are created. No public MIB file was found. IANA 4590 and 4591 are unrelated Zoom companies.
- Source: https://support.zoom.com/hc/en/article?id=zm_kb&sysparm_article=KB0066330
- Source: https://developers.zoom.us/docs/rooms/cli/

## IMAX

- PEN: 29723
- Notes: No public IMAX cinema MIB was found. IMAX NETWORKS (SHENZHEN) Ltd. is PEN 12284 and was not treated as IMAX Corp.
- Source: https://www.iana.org/assignments/enterprise-numbers

## Scala

- PEN: 25804
- Notes: Scala documents player problem reporting and REST player-state APIs. The support pages checked do not document SNMP.
- Source: https://support.scala.com/docs/about-apis-api-documentation

## URC

- Notes: The MRX-30 overview describes IP, IR, RS-232, sensor, and relay control. The manuals checked do not document SNMP. IANA 63118 is registered as URC systems and was not confirmed as Universal Remote Control.
- Source: https://device.report/manual/9196577

## RTI

- Notes: The RP-4 reference guide documents Ethernet for programming and RTiPanel, and says the RP-4 does not support control of devices via IP. SNMP is not listed. IANA 21198 is RTI-Zone and was not treated as Remote Technologies Incorporated.
- Source: https://images.salsify.com/image/upload/s--vBGCMJeJ--/ee11808f380858819348e73d4b1e881b491a8b47.pdf

## Utelogy

- Notes: Utelogy drivers may use SNMP to monitor third-party devices. Utelogy itself is a manager. No Utelogy device MIB was found.
- Source: https://www.utelogy.com/wp-content/uploads/2021/05/Utelogy-Platform-FAQs.pdf

## Liberty AV

- Notes: Domotz lists firmware, model, and reboot for Digitalinx IP and Liberty AV switchers. The page does not publish SNMP OIDs. No Liberty AV PEN was found.
- Source: https://www.domotz.com/integrations/hardware/audio-video-multimedia/liberty.php

## Peavey

- PEN: 24603
- Notes: NioNode SNMP must be enabled. The external-control guide publishes exported control OIDs under `1.3.6.1.4.1.24603.1.1.6.4.1`. The MIB file `PEAVEY-NION-NIONODE-MIB-V2.my` ships inside NWare. The public downloads page returned HTTP 403, so the MIB was not retrieved.
- Source: http://peavey.vm.bytemark.co.uk/kc/External%20control%20user%20guide.pdf

## WyreStorm

- PEN: 60050
- Notes: oidref lists only the enterprise root. No public MIB file was found.
- Source: https://oidref.com/org/iana-pen-60050

## NewTek

- Notes: The TriCaster automation guide describes network inputs. SNMP is not listed in the pages checked. No NewTek PEN was confirmed.
- Source: https://www.manualsdir.com/manuals/782222/newtek-tricaster-advanced-edition-automation-and-integration-guide.html?page=54

## Stewart Filmscreen

- Notes: The Crestron eNode module documents UDP port 5000. No Stewart Filmscreen PEN was found, and SNMP is not listed in the sources checked.
- Source: https://applicationmarket.crestron.com/content/Help/Stewart_Filmscreen/stewart_filmscreen_enode_v1_0_help.pdf

## Lowell

- Notes: The UPS-SNMP card supports UPS MIB RFC 1628 and PPC MIB, with SNMPv1, SNMPv2, and SNMPv3 listed by a reseller specification. No Lowell Manufacturing PEN was found.
- Source: https://www.lowellmfg.com/product/ups-snmp-snmp-card/

## PESA

- PEN: 13674
- Notes: Cheetah manuals name `PESA-TC.MIB` and `PESA-MATRIX.MIB`. The 512x512 manual prints `pesaMatrix ::= { pesa 1 }`, `pesaMatrixMibObjects ::= { pesaMatrix 1 }`, frame table `{ pesaMatrixMibObjects 2 }`, `pesaFrameSerialNumber ::= { pesaFrameEntry 4 }`, and `pesaFrameInvSoftwareRev ::= { pesaFrameInvEntry 6 }`. The PESA-TC assignment of `pesa` was not printed on the fetched pages, so a full numeric serial OID was not recorded. Default communities printed in the Ethernet appendix are read `public`, write `private`, and trap `public`. The Cheetah 64NEX manual prints the same read and trap defaults, write community `Private`, NETPRC port `1000`, and SNMP traps off by default. The agent is SNMPv2c and compatible with SNMPv1 managers. Current pesa.com support pages do not host the MIB download.
- Source: https://www.manualslib.com/manual/1688212/Qustream-Pesa-Cheetah-128-Series.html?page=87
- Source: https://www.manualslib.com/manual/3573827/Pesa-Cheetah-512x512.html?page=89
- Source: https://sc-journal.com/view/921907/cheetah-64nex-operation-user-s-manual-66/

## Utah Scientific

- PEN: 11434
- Notes: The product guide says SC controllers include SNMP support and that UTAH-200/XFD frames are SNMP-enabled through RCONmini. The UTAH-100 control software manual says SNMP can perform takes and read status, and that trap destinations are configured on the device. The SC-4 guide says Ethernet port 1 ships with default IP address `192.168.5.230` unless specified before shipment. The U-CON V4 guide shows an SNMP configuration button. The fetched U-CON text does not print a factory community string. A Phoenix Broadband SC4 battery-controller manual is a different product and was not used for Utah community defaults. No numeric OID or public MIB file was found.
- Source: https://utahscientific.com/wp-content/uploads/2024/04/US-Catalog-2502-web.pdf
- Source: https://utahscientific.com/support/protected/manuals/X-Series%20Control%20Software%20Manual.pdf
- Source: https://utahscientific.com/wp-content/uploads/2022/10/SC-4-Guide.pdf
- Source: https://utahscientific.com/wp-content/uploads/2022/10/UCONV4_OpsGuide.pdf

## Epiphan

- PEN: 32358
- Notes: The Pearl-2 port list checked includes SSH, HTTP/HTTPS, and RTSP. SNMP is not listed. Monitoring uses the REST or legacy HTTP API.
- Source: https://www.epiphan.com/userguides/pearl-2/Content/setup/networkPortsUsed.htm

## Sierra Video

- PEN: 22125
- Notes: The MFC-8300 manual documents an SNMP agent on port 161 using v1 or v2c, with configurable communities and trap targets. The Ross MFC-8300 guide says SNMP is a licensed DashBoard feature, gives `public` and `private` as community examples, and says MFC-8320-S and MFC-8322-S do not support SNMP. No public MIB file was found.
- Source: https://www.manualsdir.com/manuals/786914/sierra-video-mfc-8300.html?page=21
- Source: https://documentation.rossvideo.com/files/Manuals/Signal%20Processing/openGear/MFC_8300.pdf

## Tieline

- PEN: 37196
- Notes: Codecs support SNMPv1 and SNMPv2 and map codec name, location, and contact to sysName, sysLocation, and sysContact. The MIB zip downloads from the codec. The vendor note says the supported attributes are MIB-II from RFC 1213.
- Source: https://tieline.freshdesk.com/support/solutions/articles/51000276937-mib-files-for-snmp-configuration

## Comrex

- PEN: 32690
- Notes: The support page checked does not publish a MIB. The ACCESS NX Portable manual appendix for IT managers lists incoming services and does not list UDP 161 or SNMP.
- Source: https://www.comrex.com/support/
- Source: https://www.comrex.com/wp-content/uploads/2017/04/ACCESS-NX-Manual.pdf

## AVer

- PEN: 50053
- Notes: FC2020 and FV2006 manuals document SNMPv1, SNMPv2c, and SNMPv3. PTZ310/330 manuals checked do not document SNMP. No public MIB file was found.
- Source: https://www.manualsdir.com/manuals/634523/aver-fc2020-ppw-user-manual.html?page=51

## GatesAir

- PEN: 43768
- Notes: A Flexiva FAX training note names `GatesAir-transmission-smi.mib` and `TX-BASE-MIB-101126.mib` and says those files are on the customer portal. SNMP versions listed are 1 or 2 on port 161. The public MIB file was not retrieved. IRT transmitter MIBs used by some GatesAir products are already stored under `R/RS`.
- Source: https://www.gatesair.com/documents/products/broch-flexiva-high-power-jd-05232024.pdf

## Deva Broadcast

- PEN: 35833
- Serial OID: `1.3.6.1.4.1.35833.37.1.2`
- Firmware OID: `1.3.6.1.4.1.35833.37.1.1`
- Notes: `DB7001-MIB` is already in `D/Deva Broadcast`. LibreNMS discovery uses `sernum` and `fwrev`. The DB7001 manual says the MIB downloads from the device and that the unit supports SNMP v2c. The repository copy already imports `Counter32` and compiled with mibdump. The current LibreNMS copy of the same revision omits that import. DB45 and DB4004 manuals say those MIBs also download from the unit. The DB4004 manual lists read and write community `DEVA4004`. Firmware zips for DB7001 1.9.2401, DB45 3.0.2395, and DB4004 4.1.2408 contained firmware images and release notes, not MIB files.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/deva-db7001.yaml
- Source: https://broadcasteurope.de/upload_dir/shop/db7001_user_manual.pdf
- Source: https://docs.dataminer.services/connector/doc/DEVA_Broadcast_DB45.html
- Source: https://broadmax.hu/wp-content/uploads/2016/06/DEVA_DB4004_manual.pdf

## WorldCast Systems

- PEN: 5299
- Serial OID: `1.3.6.1.4.1.5299.1.1.6.2.0`
- Firmware OID: `1.3.6.1.4.1.5299.1.1.6.3.0`
- Notes: The Audemat Control Silver manual says MIBs download from the device as `mibs.zip` and lists SNMPv1 and SNMPv2c. Trap `equipmentOn` is `.1.3.6.1.4.1.5299.1.1.0.1`. A public MIB file was not retrieved.
- Source: https://cdn4.guidessimo.com/view/2210/2210527-audemat_control_silver.pdf

## Omnia

- PEN: 2899
- Notes: Omnia.9 supports SNMPv1 and SNMPv2c for status only. The MIB downloads from the unit at port 7380 path `/SNMP` after the client IP is whitelisted. No public MIB file was found.
- Source: https://docs.telosalliance.com/docs/finding-and-downloading-the-omnia9-snmp-mib-file

## Orban

- PEN: 41877
- Firmware OID: `1.3.6.1.4.1.41877.5.1.1.0`
- Notes: The 8500S manual says `8500S.mib` is installed with PC Remote and that SNMP is disabled by default. The repository already has an Orban OID index from the Zabbix 8700 template. A public MIB file was not retrieved.
- Source: https://www.manualslib.com/manual/1207580/Orban-Optimod-Fm-8500s.html?page=150

## Logitek

- PEN: 26129
- Notes: A 2009 Radio World report says JetStream includes SNMP among its protocols. The Mosaic II reference manual describes Logitek Command Protocol over Ethernet. No public MIB file was found.
- Source: https://oid-base.com/get/1.3.6.1.4.1.26129
- Source: https://www.radioworld.com/tech-and-gear/jetstream-mini-is-39nextgeneration39-ipbased-audio-router
- Source: https://manualzz.com/doc/28017565/logitek-mosaic-ii-audio-console--ae-32-audio-engine--jets...

## 2wcom

- PEN: 21529, 2wcom GmbH
- Notes: `TWOWCOM-SMI`, `TWOWCOM-COMMONVARBINDS`, and `FLEXDSR04` are already in `#/2wcom`. All three compiled with mibdump when loaded together. `caseTemperature` is `1.3.6.1.4.1.21529.3.2.4.4.7.3`. The OID index is now in `OID/#/2wcom/OIDS.csv`. IP-4c release notes say sysObjectID previously always returned `1.3.6.1.4.1.21529` and now identifies the device. The same notes print IP-4c objects under `1.3.6.1.4.1.21529.1001`, including decoder state `1.3.6.1.4.1.21529.1001.35.2.3.4.37.3.4096.1.7`. The IP-4c manual says MIB files download from the unit SNMP page and that SNMPv2 and SNMPv3 are configurable. A public IP-4c firmware zip was not retrieved.
- Source: https://download.2wcom.com/download?fspath=products%2FIP-4c_BCZS%2Fsoftware%2Fip-4c+2.17.6+release+notes.pdf
- Source: https://download.2wcom.com/products/IP-4c_BCZS/manuals/en/IP-4c_User%20Manual.pdf
- Source: https://docs.dataminer.services/connector/doc/2WCOM_IP-4C.html

## DaySequerra, RTW, NTP Technology, and NUGEN Audio

- DaySequerra PEN: 41850. The iLM8 manual documents Ethernet logging on UDP port 44600. SNMP is not mentioned in the checked iLM8 manuals. No MIB file was found.
- RTW: current TouchMonitor 5 and TMxCore pages list OSC, HTTP actions, and optional Prometheus export. SNMP is not listed. No RTW PEN was found.
- NTP Technology: Penta 720 pages list proprietary router control, Pro-Bel SW-P, and EUCON. SNMP is not listed. No NTP Technology PEN was found. PEN 3081 belongs to NTP Software.
- NUGEN Audio: VisLM manuals describe plug-in logging. SNMP is not mentioned. No MIB file was found.
- Source: https://www.daysequerra.com/
- Source: https://www.rtw.com/product-comparison-chart
- Source: https://www.digitalaudiosupport.com/
- Source: https://nugenaudio.com/files/manuals/VisLM2%20Manual.pdf
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## LiveU

- Notes: The LU800 user guide describes LiveU Central and an About screen with serial number, software version, and MAC addresses. SNMP is not mentioned in the extracted guide text. No LiveU PEN was found.
- Source: https://fccid.io/m/affdd4dc0d153683b665ada962831babfb0607479cd5235f7b72e524fb78ccea.pdf

## DiGiCo

- Notes: S-Series, SD, and Quantum control uses OSC. The guides checked do not document SNMP. Digi International PEN 332 is a different company.
- Source: https://digico.biz/wp-content/uploads/2020/02/S-Series_User_Guide_Issue_J-1.pdf

## Atomos

- Notes: The Shogun Connect manual describes Wi-Fi and Ethernet for cloud workflows. SNMP is not mentioned in the extracted manual text. No Atomos PEN was found.
- Source: https://www.bhphotovideo.com/lit_files/944204.pdf

## MediaKind

- Notes: A THWACK post says the RX8200 supports SNMP and that the MIB downloads from the device. MediaKind Controller documentation describes SNMP v2c and v3 trap destinations. A public LibreNMS issue attachment later yielded ETV base, types, alarm-trap, and configuration modules under PEN 1773. Those modules and the RX8000 modules that failed syntax checks are recorded in `Tandberg-Television.md`.
- Source: https://thwack.solarwinds.com/discussion/94351/broadcast-media-controller-monitoring-a-leg-up
- Source: https://docs.mediakind.com/traditional-products-and-appliances/components/controller/parameters/

## Draper

- Notes: Motorized screen network control uses an MC1 with an LS100 serial server, or the LVC-IP Bridge. The documents checked describe serial and UDP commands. SNMP is not listed. Charles Stark Draper Laboratory PEN 15038 is a different organization.
- Source: https://www.draperinc.com/projectionscreens/planningsheets/drapercontrolsplansheet.pdf

## Dejero

- PEN: 45396
- Notes: The TITAN Scout product brief lists SNMP v3 support and a REST API. No public MIB file was found.
- Source: https://www.dejero.com/wp-content/uploads/2026/10/TITAN-Scout.pdf

## ServiceNow use

Add a classifier only when a sourced sysObjectID or private model OID is listed. For devices whose MIB downloads from the unit, obtain that MIB before building a private-OID pattern.
