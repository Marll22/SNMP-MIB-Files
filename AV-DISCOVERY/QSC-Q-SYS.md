# QSC / Q-SYS

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## Older QSC DPM and DSP products using QSCAUDIO-MIB

- PEN: the MIB uses 1536. IANA lists 1536 as Japan Computer Industry Inc. and 1531 as QSC Audio Products.
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: `1.3.6.1.4.1.1536.1.2.2.1.1.1` (`deviceConfigModelID`)
- Serial OID: `1.3.6.1.4.1.1536.1.1.1` (`serialNumber`)
- Firmware OID: `1.3.6.1.4.1.1536.1.1.2.1` (`firmwareMajorVersion`), with minor and build beside it
- MAC OID: not published in the sources checked
- Other useful OIDs: the stored index records `deviceMonitorAmpStatusTable` `1.3.6.1.4.1.1536.1.2.2.2.3`. Amp model column `asAmpID` is `1.3.6.1.4.1.1536.1.2.2.2.3.1.4`. The CXD user manual shows the amplifier serial on the Amp ID screen and does not publish a separate CXD SNMP serial OID. Full index is `OID/Q/QSC/OIDS.csv`.
- SNMP versions: not published as a version list in the MIB file checked
- Notes: Public download `https://www.qsys.com/resource-files/productresources/dn/dpm/q_dn_dpm_managementinformationbase.mib` is the older `qscAudio.mib` revision. The repository copy already imports `NOTIFICATION-TYPE` and is the copy kept. The public download omits that import.
- Source: https://www.qsys.com/resource-files/productresources/dn/dpm/q_dn_dpm_managementinformationbase.mib
- DCP note: Q-SYS support says SNMP on a DCP 100 or 300 is enabled in DCP Manager under Edit > Network Settings, and that the MIB file is installed at `C:\Program Files (x86)\QSC Audio\DCP Manager`. The public qscAudio.mib already in this repository places `dcp` at `{ dspProcessors 1 }` and `serialNumber` at `1.3.6.1.4.1.1536.1.1.1`.
- Source: https://support.qsys.com/en_US/application-notes/how-to-|-setting-up-snmp-for-a-dcp-processor
- Source: `Q/QSC/QSCAUDIO-MIB.mib`

## Q-SYS Core

- PEN: Q-SYS help and Lua examples use enterprise 1536
- Model OID: Q-SYS help names `invDeviceModel` as the inventory model column. The numeric OID `1.3.6.1.4.1.1536.1.2.2.2.1.1.4` is listed in the official Q-SYS Lua SNMP example. GLPlugin maps that number to `invDeviceModel`.
- Serial OID: the public QSC MIB and stored `QSCAUDIO-MIB` define `serialNumber` as `{ allProducts 1 }`. The stored OID index records `1.3.6.1.4.1.1536.1.1.1`. Q-SYS Lua examples poll a remote Core on the same `allProducts` firmware branch and use scalar instance `.0`, so the serial instance to probe is `1.3.6.1.4.1.1536.1.1.1.0`. The Lua example itself polls firmware and inventory objects and does not print a serial walk.
- Firmware OID: Q-SYS Lua example polls `1.3.6.1.4.1.1536.1.1.2.1.0`, `.2.2.0`, and `.2.3.0`. Q-SYS SNMP Query help names those as firmware major, minor, and build.
- Other useful OIDs: Lua example also polls design name `1.3.6.1.4.1.1536.1.2.2.1.1.0` and inventory columns `.2.1.1.1` through `.2.1.1.7`. Help says status values are 0 Ok, 1 Compromised, 2 Fault, 3 Not Present, 4 Missing, 5 Initializing. Older help used Absent and Unknown for some of those codes.
- SNMP versions: v2c and v3
- Notes: SNMP is disabled by default on new Cores. Community and v3 user are configured by the administrator. Q-SYS Designer installs the Core MIB under `C:\Program Files\QSC\Q-SYS Designer\SNMP`. The Designer installer download from this environment returned an HTML gate, so `qscAudio_qsys.mib` was not extracted. Inventory OIDs are indexed as web-documented rows.
- Source: https://help.qsys.com/Content/Core_Manager/Core_Management/SNMP.htm
- Source: https://help.qsys.com/q-sys_9.12/Content/Control_Scripting/Using_Lua_in_Q-Sys/SNMP.htm
- Source: https://support.qsys.com/en_US/application-notes/how-to-%7C-interpret-the-snmp-values-from-a-q-sys-core
- Source: https://github.com/lausser/GLPlugin/blob/master/lib/Monitoring/GLPlugin/SNMP/MibsAndOids/QSCAUDIOMIB.pm
- Source: https://q-syshelp.qsc.com/Content/Schematic_Library/snmp_query.htm
- Source: https://de.qsys.com/resource-files/productresources/dn/dpm/q_dn_dpm_managementinformationbase.mib
- Source: `OID/Q/QSC/OIDS.csv`

## ServiceNow use

Enable SNMP on the Core before Discovery. Classify the Core from a walk of the Q-SYS inventory table after confirming those objects respond. Use `invDeviceModel` for peripheral model only after a walk shows the column is populated. Do not treat the older DPM `deviceConfigModelID` as the Q-SYS Core model OID.
