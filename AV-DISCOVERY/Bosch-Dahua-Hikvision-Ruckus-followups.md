# Bosch cameras, Dahua and Hikvision NVRs, HWg Perseus, Ruckus, Deva, and wireless follow-ups

SNMP identification notes for ServiceNow Discovery. Pull request #14 updates the Deva Broadcast OID index, so this branch does not change that index. Numeric OIDs below are from stored modules, LibreNMS discovery files, and `snmptranslate` where noted.

## Bosch IP cameras

- PEN: 3967. The stored Bosch Security row already records `serial-number` `1.3.6.1.4.1.3967.1.1.1.6`.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.3967.1.1.0`, or net-snmp `1.3.6.1.4.1.8072.3.2.10` when `manufacturer-name.0` equals `Bosch`.
- Serial OID: `serial-number` `1.3.6.1.4.1.3967.1.1.1.6`. `snmptranslate` resolved instance `.0`. LibreNMS strips leading zero pairs and punctuation from the returned string.
- Manufacturer OID: `manufacturer-name` `1.3.6.1.4.1.3967.1.1.1.7`. `snmptranslate` resolved instance `.0`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/boschcpp.yaml
- Source: OID/B/Bosch Sicherheitssysteme/OIDS.csv

## Dahua NVR and Hikvision NVR

- Dahua NVR sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.1004849.3.2.`. The MIB places dahua at enterprises 1004849. IANA assigns 37496 to Zhejiang Dahua Technology.
- Dahua model OID: `deviceType` `1.3.6.1.4.1.1004849.2.1.2.6`. `snmptranslate` resolved instance `.0`.
- Dahua serial OID: `serialNumber` `1.3.6.1.4.1.1004849.2.1.2.4`. `snmptranslate` resolved instance `.0`.
- Dahua firmware OID: LibreNMS NVR discovery reads `softwareRevision` `1.3.6.1.4.1.1004849.2.1.1.1`. `snmptranslate` resolved instance `.0`. The earlier Dahua row records firmware `1.3.6.1.4.1.1004849.2.1.2.5`. Confirm which object a live walk returns.
- Hikvision NVR sysObjectID: LibreNMS matches `1.3.6.1.4.1.50001`, or sysDescr `Hikvision company products`. IANA assigns 50001 to Scildon, not Hikvision.
- Hikvision serial OID: `hikEntityIndex` `1.3.6.1.4.1.50001.1.3`. The stored MIB description says that for a DVR this is the serial number. `snmptranslate` resolved instance `.0` from the LibreNMS module. The stored index types the object as a row. The stored Hikvision copy did not resolve in this pass.
- Hikvision model OID: `hikEntityType` `1.3.6.1.4.1.50001.1.100`. `snmptranslate` resolved instance `.0` from the LibreNMS module. Values are 1 DVR, 2 NVR, and 3 IPC.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/dahua-nvr.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/hikvision-nvr.yaml
- Source: H/Hikvision/HIKVISION-MIB.mib
- Source: OID/D/Dahua/OIDS.csv

## HWg Perseus

- PEN: 21796, HW group s.r.o.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.21796.5.1`.
- Serial OID: `serNumber` `1.3.6.1.4.1.21796.5.1.100.2`. The LibreNMS Perseus MIB comments that numeric OID. `snmptranslate` resolved instance `.0` from that module. The repository file named `PERSEUS-MIB` under `#/3Com` is a 3Com module, not the HWg Perseus MIB.
- Firmware OID: `fwVersion` `1.3.6.1.4.1.21796.5.1.100.3`. `snmptranslate` resolved instance `.0` from the LibreNMS module.
- Hardware: LibreNMS parses sysDescr with regex `(\w*.*),`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/hwg-perseus.yaml

## Ruckus Unleashed and HotZone

- PEN: 25053, Ruckus Wireless.
- Unleashed sysObjectID: LibreNMS matches `1.3.6.1.4.1.25053.3.1.5.20` and `.15`, excluding a ZoneDirector model that starts with ZD or zd. A second rule matches sysDescr regex `^Ruckus Wireless R\d{3}`.
- Unleashed model OID: `ruckusUnleashedSystemModel` `1.3.6.1.4.1.25053.1.15.1.1.1.1.9`. `snmptranslate` resolved instance `.0` from the LibreNMS module. The stored Unleashed MIB defines that object. The stored copy did not resolve in this pass. The stored Ruckus index does not list the Unleashed objects.
- Unleashed serial OID: `ruckusUnleashedSystemSerialNumber` `1.3.6.1.4.1.25053.1.15.1.1.1.1.15`. `snmptranslate` resolved instance `.0` from the LibreNMS module.
- Unleashed firmware OID: `ruckusUnleashedSystemVersion` `1.3.6.1.4.1.25053.1.15.1.1.1.1.18`. `snmptranslate` resolved instance `.0` from the LibreNMS module.
- HotZone sysObjectID: LibreNMS matches `1.3.6.1.4.1.25053.3.1.4` and excludes sysDescr regex `^Ruckus Wireless R\d{3}`.
- HotZone model OID: `ruckusHwInfoModelNumber` `1.3.6.1.4.1.25053.1.1.2.1.1.1.1`. `snmptranslate` resolved instance `.0`.
- HotZone serial OID: `ruckusHwInfoSerialNumber` `1.3.6.1.4.1.25053.1.1.2.1.1.1.2`. `snmptranslate` resolved instance `.0`.
- HotZone firmware OID: `ruckusSwRevision` column `1.3.6.1.4.1.25053.1.1.3.1.1.1.1.1.3`. `snmptranslate` resolved instance `.1`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/ruckuswireless-unleashed.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/ruckuswireless-hotzone.yaml
- Source: OID/R/Ruckus/OIDS.csv

## Deva DB7001 and Teltonika RUTX

- Deva DB7001 sysObjectID: LibreNMS matches `1.3.6.1.4.1.35833.37`.
- Deva serial OID: `sernum` `1.3.6.1.4.1.35833.37.1.2`. `snmptranslate` resolved instance `.0`.
- Deva firmware OID: `fwrev` `1.3.6.1.4.1.35833.37.1.1`. `snmptranslate` resolved instance `.0`.
- Deva hardware: LibreNMS uses sysName.
- Teltonika RUTX: LibreNMS matches net-snmp `1.3.6.1.4.1.8072.3.2.10` when `productCode.0` `1.3.6.1.4.1.48690.1.3.0` starts with RUT2, RUT360, RUT950, RUT955, RUT956, RUTX, TRB160, TRB255, or TRB500.
- Teltonika RUTX model OID: `routerName` `1.3.6.1.4.1.48690.1.2`. `snmptranslate` resolved instance `.0`.
- Teltonika RUTX serial OID: `serial` `1.3.6.1.4.1.48690.1.1`. `snmptranslate` resolved instance `.0`.
- Teltonika RUTX firmware OID: `fwVersion` `1.3.6.1.4.1.48690.1.6`. `snmptranslate` resolved instance `.0`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/deva-db7001.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/rutos-rutx.yaml
- Source: OID/D/Deva Broadcast/OIDS.csv
- Source: OID/T/Teltonika/OIDS.csv

## Riedel Artist and Bolero, Wisycom MCR54, XTA, and AKG

- Riedel Artist: the DataMiner connector polls a separate Artist SNMP agent. Default communities in that connector are public and private. The connector reads version, main IP address, node count, client card count, and an alarm table. It does not publish numeric OIDs. A ProSoundWeb post says the Artist agent is SNMPv1 and lists agent version, main and redundant IP addresses, node count, client-card count, and alarm table fields. The Artist MIB download still requires a MyRiedel login. No public Artist MIB file was retrieved.
- Riedel Bolero: the Bolero 3.1 manual checked in this pass does not mention SNMP. Beltpack status is shown in the Bolero monitoring windows.
- Wisycom MCR54: the MCR54 manual says monitor and control use USB-C or Bluetooth 5. The managing-interface line does not list Ethernet or SNMP. The MCR54 information page shows an 8-digit serial.
- XTA: the AudioCore 8.40 manual checked in this pass does not mention SNMP. XTA documents RS232, RS485, and a Moxa serial gateway for TCP/IP. No XTA SNMP MIB was found.
- AKG DMS800: the spec sheet lists Dante/AES67 and AES/EBU outputs and optional network remote control through Audio Architect. The spec sheet does not mention SNMP. No AKG DMS MIB was found.
- Lectrosonics, Audio-Technica, and Wisycom rack recheck: the DSQD protocol documents a `serial` query that returns the receiver serial over the text TCP interface. The Audio-Technica 5000/3000 protocol PDF checked in this pass does not mention SNMP. Existing identification rows remain.
- Schoeps, Countryman, and Sanken: the search in this pass found no SNMP MIB or network agent for those microphone brands.
- Source: https://github.com/SkylineCommunications/dataminer-docs-connectors/blob/main/connector/doc/Riedel_Communications_Artist_SNMP.md
- Source: https://forums.prosoundweb.com/index.php?topic=155747.0
- Source: https://wisycom.com/app/uploads/2024/10/MCR54-en-u14-A5.pdf
- Source: https://www.akg.com/on/demandware.static/-/Sites-masterCatalog_Harman/default/dw99912afa/pdfs/AKG-DMS800-Spec-Sheet.pdf
- Source: https://lectrosonics.com/wdsupport/WebHelp/dsqd/protocol/dsqd_cmd_proto.html

## ServiceNow use

Classify Bosch cameras on `1.3.6.1.4.1.3967.1.1.0` or on manufacturer-name `Bosch`, then read `serial-number.0`. Classify Dahua NVRs on prefix `1.3.6.1.4.1.1004849.3.2.` and read `serialNumber.0`. Classify Hikvision NVRs on `1.3.6.1.4.1.50001` and confirm `hikEntityIndex.0` on a walk. Classify Ruckus Unleashed on the Unleashed sysObjectIDs and read `ruckusUnleashedSystemSerialNumber.0`. Classify Deva DB7001 on `1.3.6.1.4.1.35833.37` and read `sernum.0`. Use the Riedel Artist notes only with the separately installed agent, and treat Bolero, MCR54, XTA, AKG DMS800, Schoeps, Countryman, and Sanken as negative SNMP findings from the sources checked.
