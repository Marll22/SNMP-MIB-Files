# Lynx serial OIDs, Isilon storage, Promise RAID, and remaining lighting and microphone notes

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are recorded only when a checked source published them. Pull request #14 head `20366fed` was current at the start of this pass. This branch does not change Isilon MIB files already stored under `E/EMC`, and it does not add Promise `PROMISE-RAIDV4-MIB` because pull request #14 already stores that module.

## Lynx Technik RCT5030

- PEN: 14755. IANA lists LYNX Technik AG.
- The public file `RCT5030_c300_sw124.mib` assigns product `rct5030-c300` as `{ products 49920 }` and software label `sw124` as `{ rct5030-c300 124 }`. LYNX-SMI assigns `products` as `{ lynx-technik 2 }`.
- Model OID: `typeName` is the column `{ paramEntry 1 }`, described as LYNX product type name. For this software label the column OID is `1.3.6.1.4.1.14755.2.49920.124.1.1.1`.
- Serial OID: `sNumber` is the column `{ paramEntry 56 }`, described as Serial Number. For this software label the column OID is `1.3.6.1.4.1.14755.2.49920.124.1.1.56`.
- Firmware OID: `version` is the column `{ paramEntry 6 }`, described as Device version information. For this software label the column OID is `1.3.6.1.4.1.14755.2.49920.124.1.1.6`.
- These numeric OIDs apply to RCT5030 software label 124. Other Lynx products and software labels use different product and software arcs. Walk the installed controller before using one of these OIDs on another model.
- The file header says the contents may not be copied or disclosed without prior written consent of LYNX Technik AG. The MIB file was not committed. The OID rows were indexed from the public file text and marked web-documented.
- Source: https://download.lynx-technik.com/public/SNMP/RCT5030_c300_sw124.mib
- Source: https://download.lynx-technik.com/public/SNMP/LYNX-SMI.mib

## TSL MPA1

- PEN: 6853. The stored TSL-MIB defines alarm objects and MDU12 objects. It does not define an MPA1 subtree.
- Notes: the MPA1 installation manual says every MPA1 audio monitor can be controlled over Ethernet with a web browser or with SNMP. The checked manual text does not print numeric OIDs, a MIB filename, or a default community. The TSL product page says every MPA1 control parameter is available as an SNMP command, including source-name updates.
- Do not classify an MPA1 from the MDU12 identity OID `mdu12Ident` `1.3.6.1.4.1.6853.3.1`.
- Source: https://tslproducts.com/wp-content/uploads/Manuals/Audio/mpa1_installation_and_operation_v17.pdf
- Source: https://tslproducts.com/product/snmp-control-of-the-mpa1-range/

## Dell PowerScale and Isilon OneFS

- PEN: 12124. IANA lists Isilon Ststems.
- sysObjectID: LibreNMS detects OneFS with sysObjectID `.1.3.6.1.4.1.12124.1` or with sysDescr containing `Isilon OneFS`.
- The Datadog Isilon profile also matches sysObjectID `1.3.6.1.4.1.12325.1.1.2.1.1` and comments that some OneFS agents report that Fraunhofer FOKUS value. IANA lists 12325 as Fraunhofer FOKUS. Classify a PowerScale node from sysDescr `Isilon OneFS` together with the Isilon serial object, and do not treat 12325 as a Dell enterprise number.
- Serial OID: LibreNMS reads `ISILON-MIB::chassisSerialNumber.1`. The stored MIB assigns `chassisSerialNumber` as `{ chassisEntry 3 }`, `chassisEntry` as `{ chassisTable 1 }`, and `chassisTable` as `{ node 51 }`. The column OID is `1.3.6.1.4.1.12124.2.51.1.3`. Datadog uses instance `.1`.
- Model OID: LibreNMS reads `ISILON-MIB::chassisModel.1`. The stored MIB assigns `chassisModel` as `{ chassisEntry 4 }`. The column OID is `1.3.6.1.4.1.12124.2.51.1.4`.
- Firmware: LibreNMS extracts the OneFS version from sysDescr with the pattern `Isilon OneFS`.
- Other useful OIDs: `clusterName` `1.3.6.1.4.1.12124.1.1.1` and `clusterGUID` `1.3.6.1.4.1.12124.1.1.3`.
- The repository already stores `E/EMC/ISILON-MIB.mib`. This branch does not change that file or the Isilon OID indexes.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/onefs.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/onefs.yaml
- Source: https://github.com/DataDog/integrations-core/blob/master/snmp/datadog_checks/snmp/data/default_profiles/isilon.yaml
- Source: `E/EMC/ISILON-MIB.mib`

## Promise Technology Vess RAID

- PEN: 7933. IANA lists Promise Technology Inc.
- The Vess R2000 manual says PROMISE supplies `FCMGMT-MIB.mib` and `raidv4.mib` on the software CD. Default SNMP port is 161. Default read community is `public`. Default write community is `private`.
- The public oidref copy of `PROMISE-RAIDV4-MIB` assigns `raidv4MIB` as `{ ptProduct 20 }`, `raidv4System` as `{ raidv4MIB 1 }`, and `raidv4SubsystemTable` as `{ raidv4System 2 }`.
- Model OID: `raidv4SubsystemModelName` is `{ raidv4SubsystemEntry 4 }`. The column OID is `1.3.6.1.4.1.7933.1.20.1.2.1.4`.
- Serial OID: `raidv4SubsystemSerialNumber` is `{ raidv4SubsystemEntry 5 }`. The column OID is `1.3.6.1.4.1.7933.1.20.1.2.1.5`.
- Firmware OID: `raidv4SubsystemRevision` is `{ raidv4SubsystemEntry 7 }`. The column OID is `1.3.6.1.4.1.7933.1.20.1.2.1.7`.
- Pull request #14 already stores `P/Promise Technology/PROMISE-RAIDV4-MIB.mib` and updates `OID/P/Promise Technology/OIDS.csv`. This branch does not add or change those files. The main-branch Promise OID index does not yet include the RAIDV4 serial column.
- Source: https://www.promise.com/media_bank/Download%20Bank/manual/Vess_R2000-J2000_Series_PM_v2.2.pdf
- Source: https://oidref.com/static/mibdepot/promisetech/raidv4.mib.txt

## BTESA transmitters

- PEN: 6907. IANA lists Broad Telecom, S.A. (Btesa).
- Notes: BTESA TDS, TTD-MC, and LTD pages list SNMP remote control and a web server. The TDS specification sheet says remote control is SNMP v.2 and Web Server. The checked pages do not print numeric OIDs or a MIB filename.
- Source: https://www.btesa.com/en/portfolio-items/tds-baja-potencia/
- Source: https://www.btesa.com/wp-content/uploads/2023/03/TDS_TRS_TDT-DAB_2023_esp.pdf

## Ward-Beck Systems

- PEN: 25030. IANA lists Ward-Beck Systems.
- Notes: oid-base lists only the enterprise root. No public Ward-Beck MIB file or numeric product OID was found. Radio World reported that Ward-Beck ceased manufacturing at the end of January 2021.
- Source: https://oid-base.com/get/1.3.6.1.4.1.25030
- Source: https://www.radioworld.com/global/ward-beck-will-cease-manufacturing

## Vendors checked with no public MIB

- Trinnov: the Altitude automation protocol uses TCP port 44100 or RS-232. The welcome line includes the processor version and an identifier. The checked protocol document does not mention SNMP. No Trinnov enterprise number was found.
- StormAudio: the ISP TCP/IP API listens on port 23 and uses commands such as `ssp.version` and `ssp.model`. The checked protocol document does not mention SNMP. No StormAudio enterprise number was found.
- Sonos: IANA lists 44974 as Sonos, Inc. Community notes say Sonos speakers do not support SNMP. Identity is available from the local HTTP status page on port 1400, including serial number, software version, and MAC address. That HTTP path is not an SNMP classifier.
- Litepanels: Gemini configuration uses the onboard menu, DMX, RDM, CRMX, or Bluetooth. The Gemini RDM chart lists manufacturer ID `0x01AA` for Vitec Group. The checked pages do not mention SNMP. IANA lists 23156 as Vitec Group Communications Limited and 53174 as VITEC. Those numbers are not recorded as a Litepanels classifier.
- Astera: the Titan Tube datasheet lists wired DMX, CRMX, Bluetooth, and WiFi. The technical manual shows the serial number and firmware version on the INFO menu. The checked pages do not mention SNMP. IANA 67798 is Astera Labs, a different organization. Do not classify an Astera fixture from Ateme TITAN-MIB under enterprise 27338.
- Aputure: Sidus Link Bridge uses 2.4 GHz RF and Bluetooth Mesh. The checked pages do not mention SNMP. No Aputure enterprise number was found.
- Sachtler: FHR-155 robotic heads are controlled with Vinten VRC software over the studio control system. The checked guides do not mention SNMP. No Sachtler organization name was found in the IANA enterprise file. IANA 67265 is a personal registrant named Clamor Sachtler.
- Fine Art Lighting: the company page describes moving heads, lasers, and DMX consoles. The checked page does not mention SNMP. No Fine Art Lighting enterprise number was found.
- Coles Electroacoustics: the 4038 is a passive ribbon microphone with a 4069 connector. The checked pages do not describe a network interface.
- AEA: RPQ and RPQ500 manuals describe analog preamps with XLR inputs and outputs. The checked pages do not describe a network interface or SNMP. No AEA ribbon-microphone enterprise number was found.
- Kino Flo: True Match firmware documents DMX and RDM. Spectrum OS documents Art-Net and sACN. The checked pages do not mention SNMP. No Kino Flo enterprise number was found.
- Godox: KNOWLED fixtures document DMX, RDM, CRMX, Art-Net, and sACN. The checked pages do not mention SNMP. No Godox enterprise number was found.
- Miller Camera Support: the Arrow fx manual describes RJ45 encoder outputs for pan and tilt position. The checked manual text does not mention SNMP. No Miller enterprise number was found.
- Source: https://www.dev.trinnov.com/en/downloads-library/altitude-control-protocol/
- Source: https://www.stormaudio.com/wp-content/uploads/2024/10/Stormaudio_isp_tcpip_api_protocol_fw4.6r1_v23.pdf
- Source: https://docs.vesana.org/en/integrationen/geraetekompatibilitaet/
- Source: https://help.litepanels.com/en/gemini-configuration.html
- Source: https://astera-led.com/products/titan/specs/
- Source: https://aputure.com/en-US/products/sidus-link-bridge
- Source: https://www.vinten.com/wp-content/uploads/2023/08/fh-r-155-manual.pdf
- Source: https://www.fineart-light.com/about
- Source: https://coleselectroacoustics.com/4038-studio-ribbon-microphone/
- Source: https://aearibbonmics.com/wp-content/uploads/2018/01/AEA_RPQ500_OwnersManual_2023v1-web.pdf
- Source: https://kinoflo.com/spectrum-os/2-8/
- Source: https://www.manualslib.com/manual/3718678/Godox-Knowled-M600bi-Pro.html?page=46
- Source: https://www.millertripods.com/wp-content/uploads/2023/12/D11800-2_OPM_ArrowFX_Fluid_Head.pdf

## ServiceNow use

Classify a Lynx RCT5030 only after a walk returns the product arc for the installed software label, then read `sNumber`. Classify OneFS from sysDescr `Isilon OneFS` and read `chassisSerialNumber.1`. Classify a Promise Vess subsystem from `raidv4SubsystemSerialNumber` after confirming the RAIDV4 tree. Do not classify MPA1 from the MDU12 OID. Do not classify Trinnov, StormAudio, Sonos, Litepanels, Astera, Aputure, Sachtler, Fine Art, Coles, AEA, Kino Flo, Godox, or Miller from an SNMP System OID row in this catalog. Do not classify a PowerScale node from enterprise 12325 alone.
