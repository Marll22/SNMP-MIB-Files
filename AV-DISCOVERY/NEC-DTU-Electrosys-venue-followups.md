# NEC DTU, Hitachi E-Compact HP, Electrosys CCU, and venue follow-ups

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are from stored modules, LibreNMS discovery files, and `snmptranslate` where noted. Pull request #14 stores `I/Itelco/ESSV700-1-0-MIB.mib` and updates Smartoptics, Arris, Cambium, Cisco, and related files, so this branch does not change those files.

## NEC DTU-52 transmitters

- PEN: 119, NEC Corporation.
- Notes: The DTU-52 series brochure says the transmitter includes a web server and an SNMP agent. The brochure does not publish a sysObjectID, serial OID, or MIB filename. A later search of public NEC MIB catalogs found UNIVERGE and switch modules, and no DTU transmitter MIB.
- Source: https://kipdf.com/dtu-52-series-high-power-digital-tv-transmitter_5ad8feaa7f8b9af57f8b45cc.html

## Hitachi Kokusai E-Compact HP and medium-power transmitters

- PEN: 3347, KOKUSAI DENKI Electric Inc.
- Notes: The E-Compact High-Power manual and the EC702MP / EC704MP medium-power manual both list web server and SNMP telemetry on the CM8001 controller. The medium-power manual lists USB, Ethernet, and SNMP interfaces. Neither manual prints numeric OIDs. The existing Comark row records the CMLinearMIB.zip download from the transmitter web UI.
- Source: https://fccid.io/m/9ca0c89686018f39b3a99f2e486ffe674a5acf036d65a0e7c02b15152d8448aa.pdf

## Itelco / Electrosys Northia and Thalna CCU

- PEN: 21138. IANA lists Electrosys S.r.l. The ESSV700 MIB header names Itelco Broadcast and models NORTHIA and THALNA.
- Tree: `electrosys` `1.3.6.1.4.1.21138`, CCU node `txCCU` `1.3.6.1.4.1.21138.100`.
- Status OIDs resolved with `snmptranslate` from the pull request #14 copy of `ESSV700-1-0-MIB`: `txGlobalStatus` `1.3.6.1.4.1.21138.100.1.1.11.4`, `txForward` `.11.6`, `txReflected` `.11.7`, `txCabinetTemperature` `.11.17`, `txHourElapsed` `.11.19`.
- Serial: the MIB text checked in this pass does not define a serial object.
- Notes: The MIB is SMIv1 and failed `smilint -l 3` in the earlier Itelco pass. Pull request #14 already stores the file, so this branch does not add it.
- Source: https://support.bdcast.com/support/solutions/articles/48001210548-uhf-vhf-exciter-ccu-snmp-v2-mib-files

## Controlbox TH-332B

- PEN: 17095. IANA lists Microchip Technology Inc. The stored CONTROLBOX-TH332-MIB uses enterprise 17095.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.17095.2`.
- Model OID: `deviceName` `1.3.6.1.4.1.17095.2.1.2`. `snmptranslate` resolved instance `.0`.
- Other useful OIDs: temperature `1.3.6.1.4.1.17095.2.1.3`, humidity `.1.4`, dew point `.1.5`.
- Serial: the stored MIB does not define a serial object.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/controlbox.yaml

## Argus / Alpha FXM

- PEN: 7309, Argus Technologies. LibreNMS labels the OS Alpha FXM.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.7309.6`.
- Model OID: LibreNMS reads `upsIdentProductCode` `1.3.6.1.4.1.7309.6.1.1.2`. The MIB description says that object is the UPS model designation. `upsIdentModel` `1.3.6.1.4.1.7309.6.1.1.3` is described as the product code.
- Firmware OID: `upsIdentUPSSoftwareVersion` `1.3.6.1.4.1.7309.6.1.1.4`. `snmptranslate` resolved the stored Argus-Power-System-MIB objects.
- Serial: the FXM discovery file does not name a serial object.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/fxm.yaml

## Panasonic KX-NS

- PEN: 258. IANA lists Matsushita Electric Industrial Co., Ltd.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.258.601.3`. The stored IpPbxNs-MIB names that node `nsMainProc`.
- Model and firmware: LibreNMS parses sysDescr. The KX-NS300 feature guide says sysDescr contains hardware type and software version.
- Serial: the stored IpPbxNs-MIB defines alarm trap objects and does not define a serial object.
- SNMP versions: the KX-NS300 feature guide says SNMP versions 1 and 2c, read-only, and MIB-II.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/panasonic-ns.yaml

## Alcatel-Lucent Enterprise Stellar access points

- PEN: 6486, Alcatel-Lucent Enterprise.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.6486.802`.
- Serial and model OIDs depend on the AP model. `snmptranslate` resolved OAW-AP1101 `apSerial` to `1.3.6.1.4.1.6486.802.1.1.2.1.2.1.1.1.6` and `apModel` to `.1.1.5`. OAW-AP1231 `apSerial` resolved to `1.3.6.1.4.1.6486.802.1.1.2.1.2.4.1.1.6`.
- MAC OID: OAW-AP1101 `apMacAddress` resolved to `1.3.6.1.4.1.6486.802.1.1.2.1.2.1.1.1.1`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/stellar.yaml

## Tailyn IMP-HF528

- PEN: 5833, Tailyn Communication Company.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.5833.2017`.
- Model OID: LibreNMS reads ENTITY-MIB `entPhysicalModelName.1` and also `iswSdpProductModel`. `snmptranslate` resolved `iswSdpProductModel.0` to `1.3.6.1.4.1.5833.2017.3.11.1.0`.
- Firmware OID: `iswSdpSwVersion.0` `1.3.6.1.4.1.5833.2017.3.11.2.0`.
- Serial: the discovery file does not name a chassis serial. The stored index records SFP serial column `iswDDMIA0SerialNumber` `1.3.6.1.4.1.5833.2017.4.12.2.1.5`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/tailyn.yaml

## Loop Telecom, DragonWave Compact Plus, Ericsson MINI-LINK, and SmartOptics DCP

- Loop Telecom detection sysObjectID: LibreNMS matches `1.3.6.1.4.1.823.34441`. `snmptranslate` resolved `ccSerialNumber.0` to `1.3.6.1.4.1.823.34441.1.4.1.0` and `ccPROMVersion.0` to `1.3.6.1.4.1.823.34441.1.4.3.0`.
- DragonWave Horizon Compact Plus: LibreNMS detection matches `1.3.6.1.4.1.7262.2.5`. Discovery reads `hzCpUnitSerialNo.0`, `hzCpUnitAssemblyNo.0`, and `hzCpSwInvOmniRelease` bank A. The stored index places `hzCpUnitSerialNo` at `1.3.6.1.4.1.7262.2.5.1.3.1.2`.
- Ericsson MINI-LINK PT: LibreNMS detection matches `1.3.6.1.4.1.193.223.2.1`. The stored Ericsson index names that node `ptDeviceType`.
- SmartOptics DCP: the DCP MIB description R5.3 says the platform supports ENTITY-MIB, including `entPhysicalSerialNum` `1.3.6.1.2.1.47.1.1.1.1.11` and `entPhysicalSoftwareRev` `1.3.6.1.2.1.47.1.1.1.1.10`. A posted DCP-2 walk shows sysObjectID `.1.3.6.1.4.1.30826.2` and sysDescr `Smartoptics, DCP-2`. Pull request #14 updates Smartoptics files, so those files were not changed here.

## ServiceNow use

Classify NEC DTU-52 and Hitachi Kokusai E-Compact transmitters only after a walk confirms the live sysObjectID. For the Electrosys CCU, use the `1.3.6.1.4.1.21138.100` tree and do not expect a serial object from the ESSV700 MIB. For Stellar access points, select the model-specific `apSerial` OID after the sysObjectID identifies the AP model.
