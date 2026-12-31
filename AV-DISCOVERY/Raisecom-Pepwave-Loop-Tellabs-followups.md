# Raisecom, Pepwave, Peplink, Loop, and related transport follow-ups

SNMP identification notes for ServiceNow Discovery. MIB modules named here are already stored, except where noted.

## Raisecom

- PEN: 8886, Beijing Raisecom Scientific & Technology Development Co., Ltd.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.8886`. ROAP detection also requires `rosMgmtRosVersion.0` to be absent.
- sysDescr pattern: LibreNMS discovery regex `^ROAP Version (?<version>[^,]+)`.
- Model OID: `rcSwitchHardwareVersion` `1.3.6.1.4.1.8886.6.1.1.1.2`. LibreNMS reads instance `.0`.
- Serial OID: `rcSwitchSerialNumber` `1.3.6.1.4.1.8886.6.1.1.1.14`. LibreNMS reads instance `.0`. ROS serial `rosMgmtSerialNumber` `1.3.6.1.4.1.8886.60.131.1.1.4`.
- Firmware OID: `rcSwitchRoseVersion` `1.3.6.1.4.1.8886.6.1.1.1.1`. LibreNMS reads instance `.0`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/raisecom.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/raisecom.yaml

## Pepwave and Peplink

- Pepwave PEN: 27662. LibreNMS matches sysObjectID prefix `1.3.6.1.4.1.27662`.
- Pepwave model OID: `deviceModel` `1.3.6.1.4.1.27662.200.1.1.1.1.1` in stored `P/Peplink/PEPWAVE-DEVICE.mib`. Older MAX firmware `maxFirmware` `1.3.6.1.4.1.27662.1.1.1.1` and serial `maxSerialNumber` `1.3.6.1.4.1.27662.1.1.1.2`.
- Pepwave serial OID: `deviceSerialNumber` `1.3.6.1.4.1.27662.200.1.1.1.1.2`. A Peplink forum reply read firmware at instance `.0`.
- Pepwave firmware OID: `deviceFirmwareVersion` `1.3.6.1.4.1.27662.200.1.1.1.1.3`.
- Pepwave AP serial: `apSerialNumber` `1.3.6.1.4.1.27662.200.1.1.1.1.1.1`. AP MAC `apMacAddress` `1.3.6.1.4.1.27662.200.1.1.1.1.1.2`.
- Peplink PEN: 23695. BMC Discovery records Balance 305 sysObjectID `1.3.6.1.4.1.23695`.
- Peplink model OID: `deviceModel` `1.3.6.1.4.1.23695.200.1.1.1.1.1`.
- Peplink serial OID: `deviceSerialNumber` `1.3.6.1.4.1.23695.200.1.1.1.1.2`.
- Peplink firmware OID: `deviceFirmwareVersion` `1.3.6.1.4.1.23695.200.1.1.1.1.3`.
- Notes: Pepwave and Peplink modules are stored under `P/Pepwave` and `P/Peplink`. These routers are used for bonded contribution links.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/pepwave.yaml
- Source: https://docs.bmc.com/xwiki/bin/view/IT-Operations-Management/Discovery/BMC-Discovery/Configipedia/What-you-can-discover/Supported-SNMP-Devices/Peplink/
- Source: https://forum.peplink.com/t/snmp-read-firmware-version/39697

## Loop Telecom

- PEN: 823, Loop Telecommunication International, Inc.
- Serial OID: `ccSerialNumber` `1.3.6.1.4.1.823.34441.1.4.1`. Syntax is INTEGER. Redundant controller serial `ccRedSerialNumber` `1.3.6.1.4.1.823.34441.1.4.11`.
- Firmware OID: `ccRedFirmwareVersion` `1.3.6.1.4.1.823.34441.1.4.13`. Main board version `ccMainboardVersion` `1.3.6.1.4.1.823.34441.1.4.2`.
- Model OID: slot model column `ccModelType` `1.3.6.1.4.1.823.34441.1.9.1.2`.
- Source: OID/L/Loop Telecom/OIDS.csv

## Venturi Wireless

- PEN: 3382, Venturi Wireless.
- Serial OID: `vServerSerialNumber` `1.3.6.1.4.1.3382.12.1.2.1.1.8`.
- Firmware OID: `vServerVersion` `1.3.6.1.4.1.3382.12.1.2.1.1.2`.
- Source: OID/V/Venturi Wireless/OIDS.csv

## Fort-Telecom

- PEN: 42019.
- Firmware OID: `fwVersion` `1.3.6.1.4.1.42019.3.2.2.3.1`. TLP firmware `fwVersionTLP` `1.3.6.1.4.1.42019.4.2.4.1`.
- Serial OID: not defined in the stored index.
- Source: OID/F/Fort-Telecom/OIDS.csv

## Tellabs

- PEN: 4641, Tellabs Inc (ADP). ManageEngine records Tellabs 8820 sysObjectID `.1.3.6.1.4.1.4641.1.1`, 8860 `.1.3.6.1.4.1.4641.1.2`, and 8840 `.1.3.6.1.4.1.4641.1.3`.
- Serial OID: Tellabs 1100 OLT documentation lists ENTITY-MIB. Probe `entPhysicalSerialNum` `1.3.6.1.2.1.47.1.1.1.1.11`.
- Notes: The stored `LEAN-MIB` under `T/Tellabs Ltd., Shannon` uses enterprise 42. IANA lists 42 as Sun Microsystems. Do not classify Tellabs on PEN 42.
- Source: https://www.manageengine.com/network-monitoring/device-discovery/tellabs-performance-monitoring.html
- Source: https://kb.tellabs.com/olt-snmp-interface-support

## Linear Acoustic AERO identity

- PEN: 28660.
- Model OID: printed A1K MIB places `model-name` at `{ sysinfo 1 }`. `sysinfo` is `{ a1k 2 }` and `a1k` is `{ linearAcoustic 1000 }`, so the numeric OID is `1.3.6.1.4.1.28660.1000.2.1`.
- Firmware OID: `software-version` `1.3.6.1.4.1.28660.1000.2.2`. FPGA version `fpga-version` `1.3.6.1.4.1.28660.1000.2.3`.
- Notes: Pull request #14 adds `L/Linear Acoustic/A1K-MIB.mib` and updates the Linear Acoustic OID index. This branch does not change those files. The numeric OIDs above come from the printed SNMP addendum.
- Source: https://manuals.plus/m/711e031fa0f8b85b675907f1ed2c3f934ac013c5b354291d07b6e3c00b81628d

## Junger C8000 recheck

- The public zip `Junger_Audio_SNMP_MIBs.zip` was downloaded again on 2026-12-31. The C8000 folder still contains `MIB.lnk` and `Thumbs.db`, and no C8000 MIB file. DAP4, DAP8, MAP, and VAP MIB files remain in the zip.
- Source: https://junger.audio/uploads/firmware/67dc0c6bd1befa02a8000012/Junger_Audio_SNMP_MIBs.zip

## ServiceNow use

Classify Raisecom on PEN 8886 and read `rcSwitchSerialNumber`. Classify Pepwave on PEN 27662 and Peplink Balance on PEN 23695, then read the device serial and firmware objects. Classify Loop AM3440 from `ccSerialNumber`. Do not classify Tellabs on the stored LEAN-MIB enterprise 42. For AERO.1000, read `model-name` and `software-version` under `1.3.6.1.4.1.28660.1000.2`.
