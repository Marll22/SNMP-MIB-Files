# Rittal, HWg, Imco Power, Innovaphone, and Carel chillers

SNMP identification notes for ServiceNow Discovery. Pull request #14 updates `R/Rittal/RITTAL-CMC-III-MIB.mib`, `R/Rittal/RITTAL-CMC-III-PRODUCTS-MIB.mib`, and `OID/R/Rittal/OIDS.csv`, so this branch does not change those files. Numeric Rittal OIDs below were resolved with `snmptranslate` against both the stored MIB and the pull request #14 MIB. Other modules named here are already stored.

## Rittal CMC

- PEN: 2606, Rittal GmbH & Co. KG.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.2606.4`.
- sysDescr pattern: LibreNMS discovery regex `/SN (?<serial>\S+) HW V(?<hardware>\S+) - SW V(?<version>\S+)/`.
- Serial OID: LibreNMS discovery uses the sysDescr serial capture. The pull request #14 index records unit serial `cmcTcUnit1Serial` `1.3.6.1.4.1.2606.4.2.3.3` as INTEGER.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/rittal-cmc.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/rittal-cmc.yaml

## Rittal CMC III PU and LCP

- PEN: 2606.
- CMC III sysObjectID: LibreNMS matches `1.3.6.1.4.1.2606.7` with sysDescr starting `Rittal CMC III PU`, `Rittal CMC III PU Compact`, `Rittal PDU`, or `Rittal IoT Interface`.
- LCP sysObjectID: LibreNMS matches `1.3.6.1.4.1.2606.7` with sysDescr starting `Rittal LCP`.
- Model OID: LibreNMS reads `cmcIIIDevName` column `1.3.6.1.4.1.2606.7.4.1.2.1.2` instance `.1`. `snmptranslate` resolved that instance.
- Serial OID: `cmcIIIUnitSerial` `1.3.6.1.4.1.2606.7.2.6`. LibreNMS reads instance `.0`. `snmptranslate` resolved `.1.3.6.1.4.1.2606.7.2.6.0`.
- Firmware OID: `cmcIIIUnitFWRev` `1.3.6.1.4.1.2606.7.2.4`. LibreNMS reads instance `.0`. `snmptranslate` resolved that instance.
- Other useful OIDs: article number column `cmcIIIDevArtNr` `1.3.6.1.4.1.2606.7.4.1.2.1.7`. Connected-device serial column `cmcIIIDevSerial` `1.3.6.1.4.1.2606.7.4.1.2.1.13`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/rittal-cmc-iii-pu.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/rittal-cmc-iii-pu.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/rittal-lcp.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/rittal-lcp.yaml

## Carel controllers used on Rittal chillers

- PEN: 9839, CAREL.
- sysObjectID: LibreNMS matches Rittal IT Chiller `1.3.6.1.4.1.9839.2606.1` and Rittal LCP DX Chiller `1.3.6.1.4.1.9839.2606.3311`.
- Serial OID: the LibreNMS discovery files checked do not name a serial object.
- Notes: stored Carel modules do not include the Rittal chiller MIB named by LibreNMS. These sysObjectIDs are recorded from the LibreNMS detection files.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/pcoweb-rittalchiller.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/pcoweb-rittal-lcp-3311.yaml

## HWg Poseidon, STE, and WLD

- PEN: 21796, HW group s.r.o.
- Poseidon sysObjectID: LibreNMS matches `1.3.6.1.4.1.21796.3.3`.
- Poseidon sysDescr pattern: LibreNMS discovery regex `/(?<hardware>Poseidon [0-9]+) .* v(?<version>[\d.]+)/`. A LibreNMS recording uses sysDescr `Poseidon 4002 SNMP Supervisor v2.0.15` and leaves serial empty.
- Poseidon sensor OID: `sensValue` column `1.3.6.1.4.1.21796.3.3.3.1.6`. `snmptranslate` resolved that column. The stored Poseidon index does not define a chassis serial object.
- STE sysObjectID: LibreNMS matches `1.3.6.1.4.1.21796.4.1` and excludes sysDescr `HWg-WLD`.
- WLD sysObjectID: LibreNMS matches `1.3.6.1.4.1.21796.4.1` or `1.3.6.1.4.1.21796.4.9` with sysDescr `WLD`.
- WLD serial OID: LibreNMS reads `wldSN` column `1.3.6.1.4.1.21796.4.5.4.1.4` instance `.1`. `snmptranslate` resolved that instance. The MIB describes `wldSN` as the sensor serial.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/hwg-poseidon.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/hwg-poseidon.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/hwg-wld.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/hwg-wld.yaml
- Source: `OID/P/Poseidon/OIDS.csv`
- Source: `OID/H/HW Group/OIDS.csv`

## Imco Power

- PEN used by the LS/PS modules: 33283. IANA lists 33283 as AN-D.cz. LibreNMS labels the OS Imco Power.
- LS/PS sysObjectID: LibreNMS matches `1.3.6.1.4.1.33283.1`.
- LS/PS model OID: `sdsModel` `1.3.6.1.4.1.33283.1.30.8.81`. LibreNMS reads instance `.0`. `snmptranslate` resolved that instance.
- LS/PS serial OID: `sdsSerialNumber` `1.3.6.1.4.1.33283.1.30.8.83`. LibreNMS reads instance `.0`. `snmptranslate` resolved that instance.
- LS/PS firmware OID: `sdsSoftware` `1.3.6.1.4.1.33283.1.30.8.84`. LibreNMS reads instance `.0`.
- BIG sysObjectID: LibreNMS matches `1.3.6.1.4.1.818.32.4`. IANA lists 818 as IMV Victron bv.
- BIG model OID: `imco3IdentModel` `1.3.6.1.4.1.2185.1.3.11.1.2`. LibreNMS reads instance `.0`. IANA lists 2185 as NetPartner s.r.o.
- BIG serial OID: `imPM1SystemIDserNumb` `1.3.6.1.4.1.2185.1.3.11.2.1.1.3`. LibreNMS reads instance `.0`. `snmptranslate` resolved that instance.
- BIG firmware OID: `imco3IdentSwVersion` `1.3.6.1.4.1.2185.1.3.11.1.3`. LibreNMS reads instance `.0`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/imcopower-ls110.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/imcopower-ls110.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/imcopower-big.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/imcopower-big.yaml
- Source: `OID/I/IMCO/OIDS.csv`

## Innovaphone

- PEN: 6666, innovaphone GmbH.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.6666`.
- Model OID: stored `INNO-MIB` defines product column `voiceIfProduct` `1.3.6.1.4.1.6666.2.1.1.1.7`. `snmptranslate` resolved that column. LibreNMS discovery does not name a chassis serial object.
- Notes: these gateways are used for studio and venue telephony.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/innovaphone.yaml
- Source: `OID/I/Innovaphone/OIDS.csv`

## ServiceNow use

Classify Rittal CMC III and LCP on sysObjectID `1.3.6.1.4.1.2606.7` plus the sysDescr prefix, then read `cmcIIIUnitSerial.0`. Classify older CMC units on `1.3.6.1.4.1.2606.4` and parse the sysDescr serial. Classify HWg Poseidon on `1.3.6.1.4.1.21796.3.3`. Classify Imco LS/PS on `1.3.6.1.4.1.33283.1` and read `sdsSerialNumber.0`. Classify Innovaphone on PEN 6666 and confirm `voiceIfProduct` on a walk.
