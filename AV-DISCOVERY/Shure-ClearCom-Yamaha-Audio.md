# Shure, Clear-Com, Yamaha audio, and Q-SYS Core identity

SNMP identification notes for ServiceNow Discovery. These products sit in AV rooms and often answer a control protocol when SNMP is closed. Existing manufacturer files remain the primary notes. This file records the identity commands confirmed in this pass.

## Q-SYS Core

- PEN: Q-SYS examples use enterprise 1536. IANA lists 1531 as QSC Audio Products and 1536 as Japan Computer Industry Inc.
- Serial OID: stored `QSCAUDIO-MIB` and the public QSC MIB define `serialNumber` at `1.3.6.1.4.1.1536.1.1.1`. Probe instance `.0`.
- Firmware OID: Q-SYS Lua example polls a remote Core at `1.3.6.1.4.1.1536.1.1.2.1.0`, `.2.2.0`, and `.2.3.0`.
- Model OID: inventory column `invDeviceModel` `1.3.6.1.4.1.1536.1.2.2.2.1.1.4`.
- Notes: SNMP is disabled by default. The Designer MIB was not extracted in earlier passes.
- Source: `Q/QSC/QSCAUDIO-MIB.mib`
- Source: `OID/Q/QSC/OIDS.csv`
- Source: https://help.qsys.com/q-sys_9.12/Content/Control_Scripting/Using_Lua_in_Q-Sys/SNMP.htm
- Source: https://de.qsys.com/resource-files/productresources/dn/dpm/q_dn_dpm_managementinformationbase.mib

## Shure networked audio

- PEN: 49563.
- SNMP: Shure port documentation lists SNMP 161/162 as not supported on MXA conferencing devices.
- Model and serial: ANI22, ANIUSB-Matrix, P300, and MXA310 command-string pages use TCP 2202. `< GET MODEL >` returns a 32-character model. `< GET SERIAL_NUM >` returns a 32-character serial.
- Source: https://www.shure.com/en-US/docs/systemrequirements/device-ports
- Source: https://www.shure.com/en-US/docs/commandstrings/ANI22
- Source: https://www.shure.com/en-US/docs/commandstrings/ANIUSB-Matrix
- Source: https://www.shure.com/en-US/docs/commandstrings/P300
- Source: https://www.shure.com/en-US/docs/commandstrings/MXA310

## Clear-Com Eclipse

- PEN: 42656.
- Notes: Clear-Com says Eclipse at ECS 5.2.3 does not directly support SNMP. Gemini lists SNMPv2 status parameters and says the MIB comes from Trilogy support. No Eclipse serial OID was published in the sources checked.
- Source: https://clear-com.atlassian.net/wiki/spaces/SF/pages/158690429/Matrix+Does+Eclipse+support+SNMP+messaging+at+ECS+5.2.3
- Source: `AV-DISCOVERY/Clear-Com.md`

## Yamaha MTX, MRX, and XMV

- PEN: 1182, Yamaha Corporation.
- Control: the remote-control protocol specification uses TCP 49280 on the NETWORK connector.
- Model: `devinfo productname`. The specification example returns `MTX3`.
- Serial: `devinfo serialno`. The specification example returns `ZA37640CHNET101001`.
- Firmware: `devinfo version`.
- Notes: No Yamaha audio MIB OID table was found. Do not classify these processors from Yamaha router or switch sysObjectIDs.
- Source: https://usa.yamaha.com/files/download/other_assets/5/1343735/200330_mtx_mrx_xmv_ex_rcps_v400_rev14_en.pdf

## ServiceNow use

Enable SNMP on a Q-SYS Core and read `serialNumber` after the inventory objects respond. For Shure and Yamaha processors, collect model and serial from the documented TCP command protocol. Do not add an SNMP System OID row for a device whose published ports exclude SNMP.
