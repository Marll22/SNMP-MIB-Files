# Quantum StorNext, Scalar libraries, Ross OverDrive, and remaining lighting and storage follow-ups

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are recorded only when a checked source published them or when a public MIB assignment was read and then computed from that assignment. Pull request #14 head `f4a637f8` was current during this pass. This branch does not change `OID/Q/Quantum/OIDS.csv`, Quantum MIB files, `OID/R/Ross Video/OIDS.csv`, or Ross Video MIB files, because PR #14 already updates those paths.

## Quantum StorNext appliances

- PEN: 3697. IANA lists Quantum Corporation. IANA also lists 2036 as Quantum Corporation and 3764 as Quantum Corporation, formerly Advanced Digital Information Corporation. StorNext documentation checked in this pass uses the `1.3.6.1.4.1.3697.1.50` tree.
- Serial OID: the Quantum appliance SNMP page prints `snaSerialNumber` as `.1.3.6.1.4.1.3697.1.50.1.1.6`.
- Model and platform: the same page prints `snaPlatform` as `.1.3.6.1.4.1.3697.1.50.1.1.5` and `snaApplianceModel` as `.1.3.6.1.4.1.3697.1.50.1.1.101.1.15`. Host appliance serial is `snaApplianceSerialNumber` `.1.3.6.1.4.1.3697.1.50.1.1.101.1.11`.
- Firmware OID: the page prints `snaFileSystemServerVersion` as `.1.3.6.1.4.1.3697.1.50.1.1.2` and `snaFileSystemClientVersion` as `.1.1.3`.
- Other useful OIDs: `snaDescription` `.1.3.6.1.4.1.3697.1.50.1.1.1`, `snaOnlineState` `.1.1.10`, and file-system table `.1.1.51`.
- SNMP versions: the page says that when the Main SNMP service is enabled, SNMP is granted read-only access on UDP port 161. The checked page does not print a default community string.
- Notes: MIB files are stored on the appliance under `/usr/share/snmp/mibs`. No public StorNext MIB file was retrieved, so no StorNext module was committed. StorNext 7.2.5 release notes say a Rocky Linux 8 issue returned an incomplete walk of `1.3.6.1.4.1.3697.1.50` and that the issue was fixed. Hardware health on the same appliances is documented under Dell OpenManage enterprise 674, including system status `1.3.6.1.4.1.674.10892.1.200.10.1.2.1`. Dell OID files were left unchanged.
- Source: https://qsupport.quantum.com/kb/Flare/Content/appliances/ACC/DocSite/SNMP/SNMP_MIBContents.htm
- Source: https://qsupport.quantum.com/kb/flare/Content/stornext/SNS_PDFs/725_Release_Notes.pdf
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## Quantum Scalar i40 and Scalar i80

- PEN: the printed MIB assigns `quantum` `{ enterprises 3697 }`, `storage` `{ quantum 1 }`, `library` `{ storage 10 }`, `smallTapeLibraryMIB` `{ library 10 }`, and `smallTapeLibrarySystem` `{ smallTapeLibraryMIB 1 }`. Those assignments compute serial `librarySerialNumber` `{ smallTapeLibrarySystem 5 }` as `1.3.6.1.4.1.3697.1.10.10.1.5`.
- Model OID: the guide prints `libraryModel` `{ smallTapeLibrarySystem 7 }`, which computes `1.3.6.1.4.1.3697.1.10.10.1.7`. Product name is `{ smallTapeLibrarySystem 10 }`.
- Firmware OID: the guide prints `libraryFirmwareVersion` `{ smallTapeLibrarySystem 11 }`, which computes `1.3.6.1.4.1.3697.1.10.10.1.11`.
- Trap enterprise: the same guide says traps are issued with enterprise OID `1.3.6.1.4.1.3764.1.10.10`. oidview lists `smallTapeLibraryMIB` under 3764 while listing `quantum` under 3697. Confirm a live walk before using either prefix as the only classifier.
- SNMP versions: SNMPv1, SNMPv2c, and SNMPv3. GET queries use port 161. SET commands are not enabled.
- Default community: the guide prints default community read and trap strings as `publicCmtyStr`.
- Notes: the MIB downloads from the library web client under Tools, Download SNMP MIB. The public SNMP reference guide prints the MIB text. oidview returned HTTP 403, and LibreNMS does not ship `QUANTUM-SMALL-TAPE-LIBRARY-MIB`. The module was not committed. Existing Quantum OID rows already record Scalar i3 firmware `1.3.6.1.4.1.3697.1.10.15.5.9` from a Zabbix template. That index was not edited.
- Source: https://qsupport.quantum.com/freedownloads/scalar/i40-i80/i6/6-66773-05RevA_SNMP_Reference_Guide_i6.pdf
- Source: https://qsupport.quantum.com/freedownloads/scalar/i40-i80/i7.2/6-66545-12_RevA_Scalari40i80_i7.2_UsersGuide.pdf

## Ross Video OverDrive

- PEN: 27399. IANA lists Ross Video.
- Notes: the OverDrive user guide says the OverDrive SNMP agent monitors the OverDrive Server and forwards Windows SNMP traps to the NMS. The NMS must load `ROSS-VIDEO.mib` and `OVD-MIB.mib` from `C:\ross\OverDrive\SNMP` or from the Ross Video website. The Windows SNMP trap community example is `public`. The OverDrive SNMP agent service must be started on the server. The guide does not print a serial OID. `OVD-MIB` was not in a public zip retrieved in this pass. PR #14 already changes Ross Video MIB and OID files, so those files were not modified.
- Source: https://documentation.rossvideo.com/files/Manuals%20(ARCHIVED%20DO%20NOT%20USE)/Enterprise%20Control%20Systems/OverDrive/OverDrive%20User%20Guide%20v24.0.pdf

## Sierra Video Sierra View MV-xx

- PEN: 22125. IANA lists Sierra Video Systems Inc.
- Notes: the Sierra View MV-xx manual says the factory default IP address is `192.168.0.120`. The Network tab has an SNMP version checkbox and a list of trap destination addresses. Alarm properties include Send SNMP. Alarms cover video sync loss, black, freeze, audio loss, and metadata loss. The manual does not print a MIB filename or numeric OIDs. No public Sierra View MIB was found. The existing MFC-8300 row remains the openGear SNMP note.
- Source: https://k.kramerav.com/downloads/manuals/sierra_view_mv-xx_manualv7.pdf

## Apantac multiviewers

- PEN: 31889. IANA lists Apantac LLC.
- Notes: the Tahoma hardware manual says the UIM can act as an SNMP agent for Tahoma multiviewers. DataMiner connectors for LE-20HD and Tahoma T-Sharp poll an Apantac MIB and use default communities `public` and `private`. Crescent Mi-16 SNMP is a licensed option. The Apantac resources page checked in this pass did not list a MIB download. No public Apantac MIB file or numeric OID was found.
- Source: https://docs.dataminer.services/connector/doc/Apantac_LE-20HD.html
- Source: https://www.adorama.com/col/productManuals/ACRPSLE4.pdf
- Source: https://www.apantac.com/support/resources/

## Embrionix emSFP

- PEN: 43099. IANA lists Embrionix Design inc.
- Notes: Embrionix documents a RESTful API under `/emsfp/node/v1`. A 2016 Embrionix note says the REST interface removes the earlier limit of control only through an SNMP manager or frame controller. The checked REST API document does not describe an SNMP agent or print OIDs. No public Embrionix MIB was found.
- Source: https://www.embrionix.com/storage/app/media/tools/emSFP%20Devices%20REST%20API-D008.pdf
- Source: https://www.embrionix.com/news/article/world-first-restful-10GE-SFP-PLUS

## intoPIX JPEG XS appliances

- Notes: an intoPIX JPEG XS slideshow says VICO appliances are controllable through the front panel, web interface, SNMP, and NMOS. The slideshow does not print a MIB filename or numeric OID. No intoPIX enterprise number was found in the IANA file checked, and no public intoPIX MIB was found.
- Source: https://www.intopix.com/JPEG%20XS%20In%20Action%20-%20Slideshow/intoPIX%20JPEG%20XS%20in%20Action_IBC2026-1.pdf

## Lighting, consoles, amplifiers, and archive products with no public MIB

- Prolights: the ARCSPOT M FC manual documents RDM over DMX512. The extracted manual text does not mention SNMP. Halu Connect lists Art-Net, sACN, and RDM. No Prolights enterprise number was found.
- SGM Light: the VPL network specification lists sACN and Art-Net3. The VP Processor and Network Administrator guides checked do not mention SNMP. No SGM Light enterprise number was found. Streamcore documentation uses the label SGM for a different product.
- City Theatrical: DMXcat uses Bluetooth LE, DMX, and RDM. DMXcat-E adds Art-Net and sACN. The product pages and RDM parameter sheet checked do not mention SNMP. No City Theatrical enterprise number was found.
- Blizzard Lighting: the Enigma M4 manual lists DMX and Art-Net. The checked manual text does not mention SNMP. Art-Net OEM codes identify Blizzard products and are not SNMP enterprise numbers.
- Cadac: CDC eight and CDC five manuals document MegaCOMMS over coax. The extracted manual text does not mention SNMP.
- K-array: the Kommander-KA manual documents a web app, REST API, and OSC. The extracted manual text does not mention SNMP. No K-array enterprise number was found.
- Void Acoustics: the resources page lists user guides and does not list a Void MIB. Some Void amplifiers use Powersoft platforms. Powersoft MIB files are already covered in the Powersoft notes and were not copied here.
- Lynx Studio Technology: Aurora downloads list firmware, drivers, and manuals. The Aurora(n) manual text checked does not mention SNMP. No Lynx Studio enterprise number was found.
- SiliconCore: the technology page describes LED displays and does not mention SNMP. No SiliconCore enterprise number was found.
- Ventuz: the configuration help and port list describe Ventuz Machine Service discovery and OSC statistics. The checked pages do not mention SNMP. No Ventuz enterprise number was found.
- Cache-A: Prime-Cache, Pro-Cache, and Power-Cache manuals describe Ethernet shares and a web interface. The extracted manual text does not mention SNMP. No Cache-A enterprise number was found.
- TOLIS Group: BRU downloads and the OWC acquisition note do not publish an SNMP MIB. No TOLIS enterprise number was found.
- Aldena: product pages describe antennas and EMLAB pattern software. The checked pages do not mention SNMP. No Aldena enterprise number was found.
- Source: https://static.ecmapro.com/supplierdocs/prolights-Arcspotmfc_USER_MANUAL_EN.pdf
- Source: https://ledbox.fr/wp-content/uploads/2022/08/sgm_vpl_series_network_configuration_specification-rev_a.pdf
- Source: https://www.citytheatrical.com/products/electronics/other-electronic/dmxcat-e
- Source: https://www.stagespot.com/downloads/Blizzard/Enigma%20M4%20Manual%20Rev%20C.pdf
- Source: https://www.cadac-consoles.com/_files/ugd/e3a5aa_e716a142f72045068a82c1af8d5a2987.pdf
- Source: https://mixart.ru/downloads/karray/kommander-ka-user-manual.pdf
- Source: https://voidacoustics.com/resources/
- Source: https://cdn.lynxstudio.com/go/wp-content/uploads/Auroran-Manual-Press.pdf
- Source: https://www.silicon-core.com/tech
- Source: https://www.ventuz.com/support/help/latest/VentuzIpPorts.html
- Source: https://manualzz.com/doc/38585469/cache-a-prime-cache--pro-cache--power-cache-lto-archive-a...
- Source: https://www.tolisgroup.com/downloads/macosx/
- Source: https://www.aldena.it/products/

## ServiceNow use

Classify a StorNext appliance only after a walk returns the `1.3.6.1.4.1.3697.1.50` objects, then read `snaSerialNumber`. Classify a Scalar i40 or i80 only after a walk returns `librarySerialNumber`, and check whether the agent answers under 3697 or 3764. Do not classify OverDrive, Sierra View, or Apantac from a sysObjectID until a walk returns a private enterprise value. Do not add SNMP System OID rows for Prolights, SGM Light, City Theatrical, Blizzard Lighting, Cadac, K-array, Lynx Studio Technology, SiliconCore, Ventuz, Cache-A, TOLIS Group, or Aldena from this catalog.
