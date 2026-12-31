# Bird Technologies, Evertz EQT, Quartz, and antenna monitoring follow-ups

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are recorded only when a checked source published them. Pull request #14 head `5c6b1c63` had no Bird, Evertz EQT, Quartz, Sinclair, SPINNER, or Alan Dick files; this branch does not change PR #14 files.

## Bird Technologies 4043E

- PEN: 21581. IANA lists Bird Technologies.
- Model OID: the 4043E manual prints `sensor4043EModel` as `21581.1.6.300.2`. The committed MIB resolves that object to `1.3.6.1.4.1.21581.1.6.300.2`.
- Serial OID: the manual prints `sensor4043ESerialNumber` as `21581.1.6.300.3`. The MIB resolves it to `1.3.6.1.4.1.21581.1.6.300.3`.
- Firmware OID: the manual prints `firmwareVersion` as `21581.1.6.522`. The MIB resolves it to `1.3.6.1.4.1.21581.1.6.522`.
- Other useful OIDs: forward power `1.3.6.1.4.1.21581.1.6.300.14`, reflected power `.300.15`, VSWR `.300.16`, and temperature `.300.30`. The manual prints those suffixes without the `1.3.6.1.4.1` prefix. Trap `minVswrAlarmTrap` is `1.3.6.1.4.1.21581.1.6.0.1`.
- SNMP versions: the manual documents GET, SET, and traps. It does not name SNMPv1 versus SNMPv2c.
- Notes: The 4043E product page links `4043E.zip`, which contains `BTG-MIB.mib` and `BTG-4043E-MIB.mib`. Both files passed `smilint -l 3` with the standard IETF modules on the search path, compiled with mibdump, and snmptranslate resolved the serial, model, and firmware objects. The manuals say the read, write, and trap community strings default to `public`. The 4043E manual prints the same identity OIDs as the MIB.
- Source: https://birdrf.com/rf-measurement/remote-monitoring/ethernet-sensors/4042e-4043e
- Source: https://birdrf.com/hubfs/learning-center/firmware-files/4043E.zip
- Source: https://birdrf.com/hubfs/learning-center/manual-files/920-4043E.pdf

## Bird Technologies 4042E

- PEN: 21581.
- Model OID: the 4042E manual prints `sensor4042EModel` as `21581.1.7.300.2`.
- Serial OID: the manual prints `sensor4042ESerialNumber` as `21581.1.7.300.3`.
- Firmware OID: the manual prints `firmwareVersion` as `21581.1.7.522`.
- Other useful OIDs: the manual prints aggregate forward power `21581.1.7.300.14`, reflected power `.300.15`, VSWR `.300.16`, and temperature `.300.30`.
- Notes: The product page links `BTG-4042E-MIB (1).zip`. The zip contains `BTG-MIB.mib` and `BTG-4042E-MIB.mib`. `smilint -l 3` reported that `RowStatus` is used without an import, and mibdump failed on `digitalChannelRowStatus`, so the 4042E MIB was not committed. The identity OIDs above are taken from the manual. The manual says the community strings default to `public`. The 4042E zip ships a shorter `BTG-MIB` than the 4043E zip. The committed root module is the 4043E copy, which defines the objects the 4043E MIB imports.
- Source: https://birdrf.com/hubfs/learning-center/firmware-files/BTG-4042E-MIB%20(1).zip
- Source: https://birdrf.com/hubfs/learning-center/manual-files/920-4042E.pdf

## Bird Technologies BPME

- PEN: 21581.
- Firmware OID: the stored BPME index records `bpmeFirmware` `1.3.6.1.4.1.21581.1.1.4.1.1` and `xportFirmware` `.1.1.4.1.2`.
- Other useful OIDs: forward power `fwdPwrmW` `1.3.6.1.4.1.21581.1.1.1.1.1` and VSWR `VSWRx10` `1.3.6.1.4.1.21581.1.1.1.2.1`.
- Notes: `BPMEMIB` and its OID index are already on main. The stored MIB does not define a serial object. Bird support article "MIB file for BPME" points at a BPME MIB download.
- Source: https://birdrf.zendesk.com/hc/en-us/articles/4415255742999-MIB-file-for-BPME

## Evertz EQT routers

- PEN: 6827. IANA lists Evertz Microsystems Ltd.
- Notes: The EQT series manual documents an SNMP Setup menu for trap IP addresses and read-only and read-write community strings. VistaLINK monitoring uses SNMP. The manual says to contact Evertz for the MIB. It does not print numeric OIDs or factory community defaults. Serial control uses the Quartz protocol. Do not classify an EQT from Quartz Electronics PEN 11378 unless a walk returns that enterprise.
- Source: https://evertz.com/resources/manuals/?id=553

## Quartz Electronics routers

- PEN: 11378. IANA lists Quartz Electronics Ltd., contact domain quartzuk.com.
- Notes: The Q1601 and Q1602 system manual describes Q-Link and RS-232/RS-422 control. The ManualsLib table of contents does not list an SNMP section. Cerebrum lists Quartz routers under the Evertz Quartz RCP-01 protocol, including SC-1000, Topaz, Q16-256, Xenon, EQX, and Magnum. No public Quartz MIB was found. Siretta QUARTZ cellular routers are a different product and are not classified with PEN 11378.
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers
- Source: https://www.manualslib.com/manual/3326010/Quartz-Q1601.html
- Source: https://evs.com/sites/default/files/2025-03/Cerebrum%20-%20product%20Sheet%20%2B%20protocol%20list%20V2.7.pdf

## Sinclair Technologies IntelliSENSE

- PEN: 53115. IANA lists Sinclair Technologies, a division of Norsat International Inc. PEN 4818 is Sinclair Internetworking Services and is not used here.
- Notes: The ITS200 product page lists web GUI and SNMP support. A reseller page for ITS200A says SNMP v2c and SNMP v3. Neither source prints numeric OIDs or a MIB filename. No public Sinclair MIB was found.
- Source: https://www.sinctech.com/pages/power-monitoring-system
- Source: https://www.radiotronics.co.uk/sinclair-intellisense-its200a

## SPINNER antenna monitoring

- PEN: 45974. IANA lists SPINNER GmbH.
- Notes: The AMS datasheet lists SNMPv2c on LAN1, based on IRT recommendations. The power-monitoring add-on page says the SNMP polling rate is 6 seconds. Neither source prints numeric OIDs or a MIB filename. No public SPINNER MIB was found.
- SNMP versions: SNMPv2c, as printed on the AMS datasheet.
- Source: https://products.spinner-group.com/Downloads/Spinner/555000-DS.pdf
- Source: https://products.spinner-group.com/ams-power-monitoring-add-on-bn555050C0000

## Alan Dick broadcast antennas

- PEN: 27560. IANA lists Alan Dick and Company Ltd.
- Notes: The technical downloads page lists antenna datasheets and does not list a MIB. No public Alan Dick MIB or numeric product OID was found.
- Source: https://alandickbroadcast.com/technical-downloads/

## Antelope Audio and Apogee Electronics

- PEN: no IANA registration was found for Antelope Audio or Apogee Electronics. Nearby Antelope and Apogee registrations are different organizations and are not used here.
- Notes: The Antelope Manager Server article describes LAN communication between Antelope hardware and Antelope software. The extracted article text does not mention SNMP. The Apogee Symphony I/O user guide text checked does not mention SNMP. Aimetis Symphony SNMP under PEN 34101 is a different product.
- Source: https://support.antelopeaudio.com/en/support/solutions/articles/42000101189-the-antelope-manager-server-explained
- Source: https://apogeedigital.com/usersguides/Symphony-IO-users-guide-july-2018.pdf
