# Ross Video

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited source.

## openGear frames and Ultrix routers

- PEN: 27399
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: openGear frame serial is `openGearFrameSerialNumber` 1.3.6.1.4.1.27399.1.1.2.1.2.1.8. Card serial examples from the 2022 MIB pack are `amx8952SerialNumber` 1.3.6.1.4.1.27399.1.1.41.1.132770.1.1262, `gatorSyncSerialNumber` 1.3.6.1.4.1.27399.1.1.37.1.132770.1.1262, `gatorToolboxSerialNumber` 1.3.6.1.4.1.27399.1.1.40.1.132770.1.1262, `dra8902SerialNumber` 1.3.6.1.4.1.27399.1.1.36.1.2.1.5, and `sra8901SerialNumber` 1.3.6.1.4.1.27399.1.1.35.1.2.1.5.
- Firmware OID: openGear frame firmware is `openGearFrameFirmwareRev` 1.3.6.1.4.1.27399.1.1.2.1.2.1.11. `amx8952FirmwareRev` is 1.3.6.1.4.1.27399.1.1.41.1.132770.1.1268.
- MAC OID: not published in the sources checked
- Other useful OIDs: Repository openGear card MIBs are under `R/Ross Video`. The public pack `ROSS-MIBS-20220314.zip` adds AMX8952, Gator Sync, Gator Toolbox, DRA8902, and SRA8901 modules. ACO-2200, ACO-4500, SRG-2200, SRG-4500, MC1-UHD, and the 2021 `OPEN-GEAR-FRAME` revision failed `smilint -l 3` and were not committed. DMX8259AO and MUX8258AO reuse the DMX8259 and MUX8258 module names and OID roots, so they were not stored as separate modules.
- SNMP versions: v1 and v2c on MFC-OG3-N; v2 on ULTRIX-FR12
- Notes: Ultrix guide says default SNMP community is `ultricore` and SNMP requires the Ultricore-SNMP license. openGear MFC guide says SNMP is a licensed feature and documents example communities `public` and `private`.
- Source: https://www.rossvideo.com/support/software-downloads/ross-video-snmp-mibs/
- Source: https://documentation.rossvideo.com/files/software/mibs/ROSS-MIBS-20220314.zip
- Source: https://documentation.rossvideo.com/files/Manuals/Signal%20Processing/openGear/MFC_8300.pdf

## XPression Monitor and Inception

- PEN: 27399
- sysObjectID: not published in the sources checked
- Other useful OIDs: XPression top-level `1.3.6.1.4.1.27399.4`; monitored objects under `1.3.6.1.4.1.27399.4.1`. The v12.0 guide names `ROSS-XPRESSION-MIB`, `ROSS-XPRESSION-APP.mib`, `ROSS-XPRESSION-ENGINE.mib`, `ROSS-XPRESSION-GATEWAY.mib`, and `ROSS-XPRESSION-HW.mib`. The printed `xpNumberOfApps.0` example `.1.3.6.1.4.27399.4.1.3.1.1.0` omits the `1` after `.4`.
- Notes: The v12.0 guide says the SNMP port defaults to 161 and the trap target defaults to localhost port 162, and that hardware status requires openHardwareMonitor. The Ross MIB download page lists archives that require a login. The public `ROSS-MIBS-20220314.zip` downloaded in this pass does not contain the XPression MIB files. Those files ship with the xpMonitor installer. Inception uses `ROSS-VIDEO.mib` and `RWP-MIB.mib`. The Inception guide says changing the community from `public` requires the new password on the NMS. Pull request #14 already changes Ross Video MIB and OID files, so this branch did not add XPression modules or edit `OID/R/Ross Video/OIDS.csv`.
- Source: https://www.manualslib.com/manual/4773899/Ross-3500dr-020-12-0.html?page=32
- Source: https://help.rossvideo.com/inception/help/v17.5/ConfigHelp/Online_Help_System/Procedures/Monitoring_the_System/Manage_the_Inception_SNMP_Agent.htm

## Ultrix routers

- PEN: 27399
- Notes: The Ultrix user guide says SNMP requires the Ultricore-SNMP license, uses SNMP version 2, and defaults the community name to `ultricore`. The guide names ULTRIX-NODE reference objects and does not print their numeric OIDs. On FR1 and FR2, poll `ultrixNodeAlarmsRefBStatus` for the physical reference input. The MIB download requires a Ross login. Pull request #14 already updates Ross MIB and OID files, so this branch does not add Ultrix MIB files. Do not classify an Ultrix frame from the openGear serial OIDs.
- Source: https://documentation.rossvideo.com/files/Manuals/Routers/Ultrix/User%20Guides/Ultrix%20User%20Guide%20(2101DR-004).pdf


## MFC-OG3-N and oGx SNMP option

- PEN: 27399
- Notes: The MFC-OG3-N and MFC-8322-S User Guide revision 3 says SNMP on the MFC-OG3-N is a licensed option, that the agent accepts GET and SET on default port 161 using SNMP version 1 or SNMP version 2c, and that the MFC-8322-S does not support SNMP. Read and write community strings are configurable. The guide prints `public` and `private` as examples. Trap targets use the form `##.#.#.##/aaa;bb;cc`. The Ross oGx product page lists option `SNMP-OGX` as adding SNMP to `MFC-OGX-N`, and lists `OGX-FR-CNS` as a frame with SNMP pre-installed. Pull request #14 already changes Ross MIB and OID files, so this branch did not edit those files.
- Source: https://documentation.rossvideo.com/files/Manuals/Signal%20Processing/openGear/MFC_OG3.pdf
- Source: https://www.rossvideo.com/products/signal-processing/opengear/frames-accessories/ogx-frame/

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.

## Acuity and Carbonite Black

- PEN: 27399
- Notes: The Acuity 15.0a setup manual extracted text does not mention SNMP. The Carbonite Black v15.7 user manual lists DashBoard, RossTalk, TSL, and related ports, and the extracted text does not list SNMP port 161. Factory Carbonite Black frame IP is `192.168.0.123`. Pull request #14 already changes Ross MIB and OID files.
- Source: https://documentation.rossvideo.com/files/Manuals/Production%20Switchers/Acuity/Manuals/Acuity-Setup(4820DR-120).pdf
- Source: https://documentation.rossvideo.com/files/Manuals/Production%20Switchers/Carbonite%20Black/Manuals/Carbonite-Black-Manual(4804DR-110).pdf

## Ultrix Acuity, Carbonite 15.7, and Ultrix community history

- PEN: 27399
- Notes: The Ultrix Acuity 15.0b setup manual and the Carbonite 15.7 user manual extracted text do not mention SNMP. Ultrix release notes version 6.2.0 say that as of v5.2.0 the factory default SNMP community changed from `public` to `ultricore`. Pull request #14 already changes Ross MIB and OID files.
- Source: https://documentation.rossvideo.com/files/Release%20Notes%20(ARCHIVED%20DO%20NOT%20USE)/Ultrix/Ultrix%20Release%20Notes%20Version%206_2_0.pdf

## MFC write community default

- PEN: 27399
- Notes: MFC release notes say the SNMP write community name is `private` by default. Pull request #14 already changes Ross MIB and OID files.
- Source: https://documentation.rossvideo.com/files/openGear%20Partners/MFC_Release_Notes_2.pdf

## ULTRIX-FR12 guide revision 14

- PEN: 27399
- Notes: The ULTRIX-FR12 User Guide revision 14, software 7.5, prints default SNMP community `ultricore`, SNMP version 2, and the Ultricore-SNMP license. Pull request #14 already changes Ross MIB and OID files.
- Source: https://documentation.rossvideo.com/files/Manuals/Routers/Ultrix/User%20Guides/ULTRIX-FR12%20User%20Guide%20%282101DR-604%29.pdf
