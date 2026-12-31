# MTM400, Route 6000, VF0037, Sencore IRD, WebMon, and EMR-D8020 follow-ups

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are recorded only when a checked source published them, or when a stored MIB assignment was resolved with snmptranslate. Pull request #14 head `3fbb5c3b` was current before this commit. That branch does not change Tektronix, Studer, Videoframe, Sencore, Dantel, Miteq, or Sumavision files. The 7600 SPG, D9032, and I2000 notes were already on the remote branch in `a77bc865`.

## Tektronix MTM400, MTM400A, IPM400A, and RFM300

- PEN: 128. IANA lists Tektronix, Inc.
- sysObjectID: the MTM400A programmer manual says the standard sysObjectID returns `1.3.6.1.4.1.128.5.2.16`. The later DTV monitor programmer manual for MTM400A, IPM400A, and RFM300 prints the same sysObjectID.
- sysDescr pattern: not published in the sources checked
- Model OID: `adsysProductName` `1.3.6.1.4.1.128.5.1.16.1.1`. The scalar instance is `.0`. The MTM400A manual says the value is fixed as `MTM400`. The DTV monitor manual says any DTV monitor returns `MTM400` as the model number so that it can replace an MTM400. Do not classify IPM400A or RFM300 from this string alone.
- Serial OID: not published as a chassis serial object. The MPEG structure tables use serial numbers as table-version indexes. Those indexes are not a chassis serial.
- Firmware OID: the software-component table names `aswVersion` as the component version. The checked manual pages do not print a numeric OID for that column.
- MAC OID: not published in the sources checked
- Other useful OIDs: `adsysGlobalMaintenanceMode` `1.3.6.1.4.1.128.5.1.16.1.5`. `adsysBoxName` `1.3.6.1.4.1.128.5.1.16.1.11`. The system branch is `adSystem` `1.3.6.1.4.1.128.5.1.16`. The MPEG branch is `adMpeg` `1.3.6.1.4.1.128.5.1.17`. Grass Valley iControl polls MTM400 MPEG alarms from `mifevtEventState` and prints that column as `1.3.6.1.4.1.128.5.1.17.2.12.1`.
- SNMP versions: the MTM400A and DTV monitor programmer manuals say the agent conforms to SNMP v1.
- Notes: Both programmer manuals say community `public` is used for read and write access, and that `public` still works after a second community is added. The MTM400 user manual says the MIB files download from the unit at `http://address/mib/adsys.mib` and `http://address/mib/admpeg.mib`. Those files were not retrieved from a public mirror. Grass Valley iControl lists `SNMP — Tektronix MTM400`, order `IC-SNMP-093`, new in iControl 6.04. The repository Tektronix OID index previously held only the enterprise root, Xerox Phaser printer rows, and WFM/WVR group rows. The MTM400 rows added in this pass are web-documented because the MIB files were not retrieved.
- Source: https://download.tek.com/manual/071249800web_1.pdf
- Source: https://download.tek.com/manual/077017800web.pdf
- Source: https://download.tek.com/manual/071122408.pdf
- Source: https://device.report/m/0af677b649dd3a66e8e77b59169533bc9df794985ecb6a64a88fdb82715d256c

## Tektronix WFM7200, WVR, Medius, and Sentry

- PEN: 128 for Tektronix waveform monitors. Sentry notes already in this catalog use Telestream PEN 47445. A Sentry sysObjectID was not published in the sources checked.
- Notes: The WFM7200 user manual says `wfm_mon.mib` and `wfm8000.mib` download from the instrument web page, that SNMP and traps must be enabled, and that traps can be sent to up to four addresses. The manual says the public community string is required to read and the private community string is required to write. It does not print the factory values of those strings. The WFM/WVR MIB manual places `macAddress` at `{ gen 10 }`, which is `1.3.6.1.4.1.128.5.2.10.1.10`, and `swVersion` at `{ gen 3 }`. Grass Valley iControl lists `SNMP — Tektronix WFM 7200`, order `IC-SNMP-181`, `SNMP — Tektronix WVR611`, order `IC-SNMP-020`, and `SNMP — Tektronix WVR7200`.
- Medius: the Medius Application Manager user manual says Sentry supports up to four SNMP trap destinations, and that the Sentry network page has a Download MIB link. The manual does not print numeric OIDs. iControl lists `SNMP — Tektronix Medius`, order `IC-TEKTRONIX-MEDIUS`.
- Sentry: the iControl Sentry plug-in defaults printed by the supported-device guide are poll interval 10 seconds, retries 1, timeout 5 seconds, read community `Public`, and write community `Private`. Those are plug-in defaults. iControl lists `SNMP — Tektronix Sentry`, order `IC-TEKTRONIX-PROBE`. A DataMiner Sentry Edge connector page also uses get community `public` and set community `private`. That connector default was not treated as a Tektronix factory statement.
- Source: https://download.tek.com/manual/077066700web.pdf
- Source: https://download.tek.com/manual/077026103web.pdf
- Source: https://download.tek.com/manual/Medius-Application-Manager-User-Manual-V10.1-077300903.pdf
- Source: https://device.report/m/0af677b649dd3a66e8e77b59169533bc9df794985ecb6a64a88fdb82715d256c

## Studer Route 6000

- PEN: 26997 is Studer Professional Audio GmbH. PEN 11386 is Studer. The Route 6000 product information does not say which enterprise number the agent uses.
- Firmware OID: Appendix B prints Route 6000 software version as the relative OID `.5.2`. It prints platform version as `.5.1`. It marks hardware and OS version as MIB-II `1.3.6.1.2.1.1.1`. The appendix does not print the private enterprise prefix, so `.5.2` was not expanded to a full OID.
- Other useful OIDs: Appendix B prints relative OIDs for D21m rack state, including expected rack count `.1.30.100` and available rack count `.1.30.101`. The appendix says MIB-II objects are handled by the Windows SNMP agent.
- Notes: The September 2009 Route 6000 product information says SNMP is an integral part of Route 6000 software V2.1, that a MIB describes the managed objects, and that traps are configured in `snmp.xml`. Swiss Sound September 2008 says SNMP traps and polls were added in Route 6000 software 2.0 and would be available by default. The checked pages do not print a community default. Grass Valley iControl lists `SNMP — Studer Route 6000 Audio Routing System`, order `IC-SNMP-204`. No public `studer.mib` for Route 6000 was retrieved. A Solar Monitor page that mentions `studer.mib` is a solar-inverter example and was not used.
- Source: https://essaudio.pl/pdf/route6000/02.pdf
- Source: https://www.reeltoreel.nl/studer/Public/SwissSound/SwissSound51eSep08.pdf
- Source: https://www.manualsdir.com/manuals/795995/grass-valley-icontrol-supported-devices-v2.html?page=75

## Videoframe VF0037 GPI VNODE

- PEN: 4596
- sysObjectID: the stored `VIDEOFRAME-GENERIC-MIB` says sysObjectID is taken from the `vfRegistrations` branch. The stored registrations MIB assigns `vfProductsGPIAgentReg` to `1.3.6.1.4.1.4596.6.2.3` and describes it as `VF100 GPI SNMP Agent`. No checked source says a VF0037 returns that registration. Do not classify a VF0037 from `.6.2.3` until a walk shows it.
- Model OID: `vfBoxPartNo` column `1.3.6.1.4.1.4596.3.1.3.1.3`
- Firmware OID: `vfBoxSoftwareRev` column `1.3.6.1.4.1.4596.3.1.3.1.8`
- Notes: Grass Valley iControl describes the VF0037 GPI VNODE as a small signal-monitoring unit with relay outputs that can report defects to an SNMP manager. The iControl ordering table names plug-in `GPI VNODE`. The manualsdir copy of that guide prints order `IC-SNMP-097`. The checked iControl pages do not print a VF0037 MIB filename or community default.
- Source: V/Videoframe Systems/VIDEOFRAME-GENERIC-MIB.mib
- Source: V/Videoframe Systems/VIDEOFRAME-REGISTRATIONS-MIB.mib
- Source: https://www.manualsdir.com/manuals/795995/grass-valley-icontrol-supported-devices-v2.html?page=83
- Source: https://device.report/m/0af677b649dd3a66e8e77b59169533bc9df794985ecb6a64a88fdb82715d256c

## Sencore MRD 4400 and MRD 3187B

- PEN: 9986. IANA lists Sencore.
- Notes: The May 2025 MRD 4400 manual lists read-only community `public` and read-write community `private`, and says the unit stores the SNMP MIB files for the installed software so they can be downloaded from the unit. The same manual lists Net-SNMP 5.7.1. It does not print a sysObjectID or a serial OID. The October 2011 MRD 3187B manual SNMP screens show RO community name `public` and RW community name `private`. That manual says the Sencore MIB modules download from the web client under SNMP MIB Modules. Grass Valley iControl lists MRD 3187B and MRD 4400. No public Sencore IRD MIB file was retrieved.
- Source: https://www.sencore.com/wp-content/uploads/2025/05/MRD-4400-Manual-8032Z.pdf
- Source: https://www.manualslib.com/manual/630289/Sencore-Mrd-3187b.html?page=174
- Source: https://www.manualslib.com/manual/630289/Sencore-Mrd-3187b.html?page=175
- Source: https://www.manualslib.com/manual/630289/Sencore-Mrd-3187b.html?page=196

## Dantel WebMon Edge-Matrix

- PEN: 994
- sysObjectID: a LibreNMS simulator recording for WebMon Matrix stores sysObjectID `1.3.6.1.4.1.994.3.4` and sysDescr `WebMon Matrix`. That recording is a test fixture, not a Dantel manual. Confirm a live walk before adding a Discovery System OID row.
- sysDescr pattern: the same recording shows `WebMon Matrix`
- Model OID: the stored MIB defines `systemGeneralProductType` as `{ systemGeneral 70 }`. `snmptranslate` resolved that object to `1.3.6.1.4.1.994.3.4.7.1.70`. The MIB enumerates `webmon-edge(0)` and `webmon-matrix(1)`. The scalar instance is `.0`.
- Serial OID: the stored MIB objects checked in this pass do not define a chassis serial.
- MAC OID: the stored MIB defines `systemGeneralMacAddress` as `{ systemGeneral 54 }`. `snmptranslate` resolved that object to `1.3.6.1.4.1.994.3.4.7.1.54`. The scalar instance is `.0`.
- Notes: The repository already stores `D/Dantel/WEBMON-EDGE-MATRIX-MIB.mib`. Grass Valley iControl lists PointMaster and WebMon Edge/Matrix. The checked iControl pages do not print WebMon numeric OIDs.
- Source: D/Dantel/WEBMON-EDGE-MATRIX-MIB.mib
- Source: https://github.com/librenms/librenms/blob/master/tests/snmpsim/webmon_matrix.snmprec
- Source: https://device.report/m/0af677b649dd3a66e8e77b59169533bc9df794985ecb6a64a88fdb82715d256c

## Miteq modulator 172138 and NSU1 160061

- PEN: 14994. IANA lists MITEQ, Inc.
- Notes: Grass Valley iControl lists modulator 172138 with plug-in `SNMP — Miteq modulator`, order `IC-SNMP-247`, and NSU1 160061 with plug-in `SNMP — Miteq NSU1 Switchover`, order `IC-SNMP-246`. The guide says the NSU plug-in is compliant with MIB `MITEQ-172138` and uses RFC 1213 `sysUpTime` for communication and restart checks. The checked iControl pages do not print numeric OIDs for those alarms. No public copy of `MITEQ-172138` was retrieved. Do not apply the DNB serial OID `1.3.6.1.4.1.14994.25.163995.1.24` to a 172138 modulator unless a walk shows that firmware branch. DataMiner and SatService connector pages use public and private communities for other Miteq products. Those connector defaults were not treated as a 172138 factory statement.
- Source: https://www.manualsdir.com/manuals/795995/grass-valley-icontrol-supported-devices-v2.html?page=50
- Source: https://www.manualsdir.com/manuals/795995/grass-valley-icontrol-supported-devices-v2.html?page=53
- Source: https://device.report/m/0af677b649dd3a66e8e77b59169533bc9df794985ecb6a64a88fdb82715d256c

## Sumavision EMR-D8020

- PEN: the existing Sumavision EMR3.0 notes use the enterprise number already recorded for that platform. This pass did not find a separate EMR-D8020 sysObjectID.
- Notes: Grass Valley iControl lists EMR-D8020, new in iControl 6.02, with plug-in `SNMP — Sumavision_EMRD8020 IRD`, order `IC-SNMP-239`. The guide names MIB points including `dvbs2InLockStatus`, `asiInLockStatus`, and `gbeInLockStatus`, and uses RFC 1213 `sysUpTime` for health. It does not print numeric OIDs for those private points. The plug-in read community default printed by the guide is `public`. An EMR3.0 operation guide says the platform supports SNMP v1/v2c and a MIB library. The same guide prints eManager login password `sumavision` and web password `sumavisionrd`. Those are application and web passwords, not SNMP community strings. Do not use them as Discovery credentials. Public EMR3.0 MIB files were already indexed earlier because they failed validation.
- Source: https://device.report/m/0af677b649dd3a66e8e77b59169533bc9df794985ecb6a64a88fdb82715d256c
- Source: https://data.nag.wiki/Sumavision/Manuals/EMR3.0%20Operation%20GuideV4.0.pdf

## Ensemble Designs Avenue

- PEN: 19021
- Notes: Grass Valley iControl lists Avenue Modular Interfaces with plug-in `SNMP — Ensemble Design Avenue`, order `IC-SNMP-087`. The checked iControl pages do not print numeric OIDs. The earlier Avenue notes still apply: SNMP v1 reports frame and slot status, traps are not supported, and no ASN.1 MIB file was found.
- Source: https://device.report/m/0af677b649dd3a66e8e77b59169533bc9df794985ecb6a64a88fdb82715d256c

Classify an MTM400-family monitor from sysObjectID `1.3.6.1.4.1.128.5.2.16`, then read `adsysProductName.0` and remember that IPM400A and RFM300 also return `MTM400`. Do not expand Route 6000 relative OIDs until a walk shows the enterprise prefix. Do not classify a VF0037 from the VF100 GPI registration until a walk shows that value. Do not treat the LibreNMS WebMon fixture as a vendor sysObjectID without a live walk.
