# K-Frame community and traps, Calrec Brio and Summa, Ross Acuity and Carbonite Black, Lawo Power Core, MediorNet TDM 7.2, Vega 30 communities, FOR-A MFR defaults, RGBlink FLEXpro16, VN-Matrix 250, and Dante Security DN9231-4

SNMP identification notes for ServiceNow Discovery. Pull request #14 head `ed53b7e9` was current before this commit. This commit does not change PR #14 files, FOR-A MIB or OID files, Ross MIB or OID files, or `OID/README.md`.

## Grass Valley K-Frame community, license, and traps

- PEN: 4947.
- The K-Frame Installation and Service Manual page 286 says: if you are not using the `public` community, enter the name of the community to be used. Up to three trap destination IP addresses can be entered. SNMP configuration fields stay grayed out until a valid license is present.
- Page 284 says SNMP licensing is based on the Video Processor Frame System ID. All control panels associated with that frame use the same SNMP license. An unlicensed frame still runs the minimal SNMP agent from the operating system. The 2025 K-Frame datasheet names license `K-FRM-LIC-SNMP`.
- Page 285 prints example frame web address `http://192.168.1.170`. That is an example URL, not a confirmed factory IP.
- Page 287 names traps `vsmPowerSupplyStatusChange`, `vsmFanStatusChange`, `vsmTempStatusChange`, `vsmModuleStatusChange`, `vsmReferenceStatusChange`, and `gvgElStateChange`. Numeric trap OIDs were not printed.
- Source: https://www.manualslib.com/manual/1991449/Belden-Grass-Valley-K-Frame.html?page=284
- Source: https://www.manualslib.com/manual/1991449/Belden-Grass-Valley-K-Frame.html?page=286
- Source: https://www.manualslib.com/manual/1991449/Belden-Grass-Valley-K-Frame.html?page=287
- Source: https://www.grassvalley.com/wp-content/uploads/2025/05/K-Frame_Switchers_DS-PUB-3-0572D-EN.pdf

## Calrec Brio, Hydra2, and Summa

- PEN: 21784.
- The Hydra2 Installation Manual says all Calrec consoles feature System Status, and that all Calrec console and Master Router PCs provide an SNMP agent. The same manual names Brio as a Calrec trademark and describes the BR-IO rack for Brio 36. The fetched Hydra2 text does not print a community string, a MIB filename, or a numeric OID.
- The Artemis installation manual figure for the SNMP configuration tab shows trap destination port 162, and port 0 to disable the second destination. Default HTTP configuration port remains 80.
- The Summa User Manual V7.0-V8.1 release notes mention improvements to the reliability of the SNMP service and to the SNMP system. The Summa Installation Manual Issue 13 text checked in this pass does not print the localhost SNMP agent procedure. Do not copy the Hydra2 agent screens onto Summa until a Summa source prints that procedure.
- Source: https://calrec.com/wp-content/uploads/2019/10/Hydra2-Installation-manual-926-153-Iss-27-Lo.pdf
- Source: https://calrec.com/wp-content/uploads/2020/01/Artemis-Installation-Manual-926-149-Iss29-Lo.pdf
- Source: https://calrec.com/wp-content/themes/calrec/pdf/Summa%20User%20Manual%20(926-195%20Iss6%20V7.0-V8.1%20Lo).pdf
- Source: https://calrec.com/wp-content/uploads/2019/10/Summa-Installation-Manual-926-192-Iss13-Lo.pdf

## Ross Acuity and Carbonite Black

- PEN: 27399.
- The Acuity 15.0a Setup Manual, part 4820DR-120-15.0, release November 2025, was searched for SNMP. The extracted text does not mention SNMP or port 161.
- The Carbonite Black User Manual v15.7 lists network ports FTP 21, SSH 22, DashBoard 5253, SLP 427, Web Server 80, RossTalk 7788, SFTP 2222, TFTP 69, GVG LUA 2100, and TSL 5727. The extracted text does not list SNMP port 161. Factory frame IP is `192.168.0.123`.
- Pull request #14 already changes Ross MIB and OID files. Those files were not changed here.
- Source: https://documentation.rossvideo.com/files/Manuals/Production%20Switchers/Acuity/Manuals/Acuity-Setup(4820DR-120).pdf
- Source: https://documentation.rossvideo.com/files/Manuals/Production%20Switchers/Carbonite%20Black/Manuals/Carbonite-Black-Manual(4804DR-110).pdf

## Lawo Power Core and ruby

- PEN: 14859.
- The Power Core User Manual V8.0.0 describes a CAN port for a ruby control surface and Ember+ paths such as `/Ruby/System/Identify`. The extracted manual text does not mention SNMP.
- The DataMiner Lawo Power Core connector uses Ember+ on default port 9000. That connector is not an SNMP classifier.
- Source: https://docs.lawo.com/files/100213203/115779348/1/1722251712000/Power+Core+User+Manual+V8.0.0_1.pdf
- Source: https://docs.dataminer.services/connector/doc/Lawo_Power_Core.html

## Riedel MediorNet TDM 7.2

- PEN: 23056.
- The MediorNet TDM 7.2 User Manual page 128 says an SNMP interface on UDP/IP port 161 provides read-only access via SNMPv2. Activate Selected enables the protocol on the selected frame. Deactivate Selected disables it. The fetched page does not print a factory community string. Search snippets that claim community `public` were not confirmed on that page.
- The manual table of contents lists MN-MicroN and MN-MicroN-UHD as MediorNet hardware. Use the existing MediorNet serial and packageVersion OIDs only after a walk confirms the frame answers them.
- Source: https://www.manualslib.com/manual/3010726/Riedel-Mediornet-Tdm-7-2.html?page=128

## Snell Vega 30 community wording

- PEN: 6419.
- Vega 30 RollCall template page 131 says the read-only community is typically set to `public` and the read-write community is typically set to `Private`. The trap community field is configurable. The page says the P button returns a setting to its preset default value, and it does not print those preset values. Treat `public` and `Private` as typical values, not as confirmed factory defaults.
- Source: https://www.manualslib.com/manual/1411242/Snell-Advanced-Media-Vega-30.html?page=131

## FOR-A MFR community defaults

- PEN: 20175. IANA also lists 53483 as FOR-A ELETEX Co., Ltd. Do not use 53483 for an MFR router without a walk.
- The MFR-4000/6000 Web-based Control manual version 1.04 prints community defaults Read-Only `public`, Read-Write `private`, and Trap `public`. Community names are 16 characters maximum. Default trap destination IP addresses are `0.0.0.0`. The manual says the router can be monitored with SNMPv2C.
- Existing MFR OIDs remain `mfrMuCpu1FirmVer` `1.3.6.1.4.1.20175.1.304.3.7` and `mfrMuCpu1Mac` `1.3.6.1.4.1.20175.1.304.3.6`. Pull request #14 already updates FOR-A MIB and OID files, so those files were not changed.
- Source: https://www.for-a.com/assets/mfr4000/items/MFR4000_6000_Web_Control-E-V1_04_SC.pdf

## RGBlink FLEXpro16

- No RGBlink name was found in the IANA enterprise-numbers file checked in this pass.
- The FLEXpro16 user manual V1.0 prints default IP `192.168.0.100` for FLEXpro16 and `192.168.0.200` for CPX. The status screen can show serial, fan speed, and temperature. The extracted manual text does not mention SNMP.
- Source: https://pixelcom.ae/media/catalogue/docs/sclad/rgblink-flexpro16/flexpro16-user-manual-en-v1-0-20240410.pdf

## Extron VN-Matrix 250

- PEN: 18026.
- The VN-Matrix 250 series manual says the SNMP Community field authenticates messages between the VNM 250 system and the NMS. By default the field is set to `public`. A numeric sysObjectID was not printed on the fetched excerpt.
- Source: https://www.manualslib.com/manual/1546538/Extron-Electronics-Vn-Matrix-250-Series.html

## Dante Security DN9231-4

- The DN9231-4 installation and operation manual is marked Dante Security Inc. That name is not Audinate. IANA enterprise-numbers checked in this pass has no Dante Security Inc. registration. Do not use Audinate PEN 31682 for this encoder.
- The manual says SNMP is enabled under Setup > System Options > SNMP. The encoder supports SNMP version 2c and 3. Factory default Read Community is `public`. Trap version, IP address, and community are configurable. The manual says to contact support for MIB details. No numeric OID was printed.
- Source: https://www.manualslib.com/manual/1199193/Dante-Dn9231-4.html?page=47
