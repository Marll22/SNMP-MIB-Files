# Euphonix, Samsung ME-B, Microsoft IPG, and VIVOE follow-ups

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are recorded only when a checked source published them. Pull request #14 head `2310d395` was current at the start of this pass. That commit updates Advantech MIB and OID files, so this branch did not add an Advantech MIB or change `OID/A/Advantech/OIDS.csv`. PESA and the earlier intercom, router, optical, and facility notes were already on the remote branch in `2e3090ff`.

## Euphonix System 5 and Advantech SNMP-1000

- PEN: 30588. IANA lists Euphonix, Inc. The SNMP-1000 card MIB assigns `advantech` to `{ enterprises 10297 }`. IANA lists 10297 as Advantech Co., Ltd. A walk of a System 5 SNMP card should be checked before classifying the console from PEN 30588.
- Model OID: the downloaded SNMP-1000 MIB text assigns `atSysInfoModel` to `{ atSysInformation 1 }`. With `atSysInformation` under `1.3.6.1.4.1.10297.1.1.1`, that object is `1.3.6.1.4.1.10297.1.1.1.1`.
- Firmware OID: the same text assigns `atSysInfoFirmwareRev` to `{ atSysInformation 2 }`, which is `1.3.6.1.4.1.10297.1.1.1.2`.
- Serial OID: the downloaded MIB text does not define a serial object.
- Notes: The System 5 installation guide says SNMP monitoring is available in the SC263 System Computer, the DF66 SuperCore, and the CO600 MADI changeover switch. The SNMP card monitors fan speed, temperature, power-supply status, and voltage, and has its own Ethernet port. A 2013 service note says the card is an Advantech SNMP-1000, that the DF66 card address in that note is `192.168.0.100`, and that the card account is `advantech` or `euphonix` with password `admin`. The SNMP-1000 user manual says the default administrator name is `advantech`, the default administrator password is `admin`, and the default read-only community is `public`. The fetched manual excerpt does not print a default write community. Advantech publishes a MIB driver download named `snmp1000`. The downloaded file is an SMIv1 `Advantech-MIB` dated 3/20/2002. `smilint -l 3` reported syntax errors, illegal DisplayString size restrictions, and a bad import named `RFC11155-SMI`, so the file was not committed. Pull request #14 already updates Advantech files, so those OIDs were not added to the Advantech OID index.
- Source: https://www.iana.org/assignments/enterprise-numbers/?q=Euphonix
- Source: https://manualzz.com/doc/83239898/euphonix-system-5-installation-manual
- Source: https://www.audioperception.com/pro-tools/7066-changing-snmp-settings-on-s5-or-max-air-console
- Source: https://advdownload.advantech.com/productfile/Downloadfile2/1-OONCU/SNMP-1000_manual_ed4.pdf
- Source: https://www.advantech.com/en-us/support/details/driver?id=1-9739E

## Samsung ME-B and large-format displays

- PEN: 236. The existing Samsung row already records this enterprise number.
- Serial: the Samsung Multiple Display Control protocol returns a 15-character serial for command `0x0B`. That command is MDC, not SNMP.
- SNMP versions: a Samsung LFD firmware release note for Kant-M version 2120.2 says SNMP version 3 was added for user authentication on the SNMP connection.
- Notes: Grass Valley iControl lists plug-in `SNMP — Samsung ME-B Series Monitor`, order `IC-DR-015`. The checked iControl page describes RS232C and RJ45 control and does not print a MIB filename or numeric OID. The existing Samsung discovery note still applies: stored Samsung modules are printer MIBs, and no display sysObjectID was found.
- Source: https://www.manualsdir.com/manuals/795995/grass-valley-icontrol-supported-devices-v2.html?page=71
- Source: https://vgavro.github.io/samsung-mdc/MDC-Protocol.pdf
- Source: https://magar-ltd.co.il/files/LFD%20FW/QMN_QBN_QEN_OMN_OHN_OMN-D_OHN-D_VMR-U_QMR_QBR_QHR_QBR-T_SHR_OHF-S_QMT_QBT_T/T-KTM2ELAKUC-2430.3_Release_Note.pdf

## Microsoft Interactive Program Guide

- PEN: 311 is the Microsoft enterprise number used by Windows MIBs. The iControl guide does not print a Microsoft IPG sysObjectID.
- Other useful OIDs: the Windows Host Resources driver measures storage with HOST-RESOURCES-MIB. `hrStorageTable` is `1.3.6.1.2.1.25.2.3`.
- Notes: Grass Valley iControl lists plug-in `SNMP — Microsoft IPG Server`, order `IC-SNMP-106`, and `SNMP Host Resource MIB`, order `IC-SNMP-135`, for Windows 7. The guide says the Windows SNMP Agent component must be enabled first, and that storage alarms repeat per storage device. No Microsoft IPG private MIB was found. Discovery should classify the Windows host from the Windows SNMP agent, not from a private IPG enterprise tree.
- Source: https://device.report/m/0af677b649dd3a66e8e77b59169533bc9df794985ecb6a64a88fdb82715d256c
- Source: https://www.manualsdir.com/manuals/795995/grass-valley-icontrol-supported-devices-v2.html?page=46

## VIVOE video-over-Ethernet devices

- PEN: 35990. IANA lists UK MOD DE&S. The stored `VIVOE-MIB` assigns `desle` to `{ enterprises 35990 }` and `vivoeMIB` under `desleProducts`.
- Model OID: the stored OID index records `devicePartNumber` `1.3.6.1.4.1.35990.3.1.1.3`.
- Serial OID: `deviceSerialNumber` `1.3.6.1.4.1.35990.3.1.1.4`.
- Firmware OID: `deviceSoftwareVersion` `1.3.6.1.4.1.35990.3.1.1.6`. The same index also records `deviceFirmwareVersion` at `.1.1.7`.
- Notes: The repository already stores `VIVOE-MIB.mib` under the Defence Equipment directory and indexes those objects. This pass did not change that MIB or OID index. The MIB describes cameras, sensor interfaces, and display interfaces in a Vetronics Infrastructure for Video Over Ethernet architecture. No factory community was printed in the stored module header.
- Source: D/Defence Equipment and Support (DE&S) Land Equipmen/VIVOE-MIB.mib
- Source: OID/D/Defence Equipment and Support (DE&S) Land Equipmen/OIDS.csv
