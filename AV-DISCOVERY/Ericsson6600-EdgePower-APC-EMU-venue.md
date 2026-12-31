# Ericsson 6600, EdgePower, APC EMU, MGE UPS, and AV rechecks

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are from stored modules, LibreNMS discovery files, and `snmptranslate` where noted. Pull request #14 updates Ubiquiti, D-Link, Sensatronics, and Telos files, so this branch does not change those files.

## Ericsson 6600 series

- PEN: 193, Ericsson AB.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.193.81.1.1.3` and excludes sysDescr `MINI-LINK Traffic Node`. The Traffic Node row already records the same sysObjectID.
- Hardware OID: ENTITY-MIB `entPhysicalDescr.1`.
- Serial: the 6600 discovery file does not name a serial object. The stored Ericsson index records radio serial column `xfSdcOduSerialNumber` `1.3.6.1.4.1.193.81.3.4.3.1.10.1.8`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/ericsson-6600.yaml

## Ubiquiti EdgePower and UniFi USP

- EdgePower detection sysObjectID: LibreNMS matches `1.3.6.1.4.1.10002.1` when `ubntModel` `1.3.6.1.4.1.41112.1.5.1.1` contains `EP-`. IANA lists 10002 as Frogfoot Networks. Do not treat 10002 as a confirmed Ubiquiti registration without a device walk. IANA lists 41112 as Ubiquiti Networks, Inc.
- EdgePower model OID: `ubntModel` `1.3.6.1.4.1.41112.1.5.1.1`. `snmptranslate` resolved instance `.0`.
- EdgePower serial OID: `ubntSerialNumber` `1.3.6.1.4.1.41112.1.5.1.2`. `snmptranslate` resolved instance `.0`. The EdgePower discovery file itself names model and firmware, not serial. The serial object is the same EdgeMAX object already recorded for UFiber.
- EdgePower firmware OID: `ubntVersion` `1.3.6.1.4.1.41112.1.5.1.3`.
- UniFi USP: LibreNMS matches net-snmp sysObjectID `1.3.6.1.4.1.8072.3.2.10` when sysDescr matches `/^USP-/`. Hardware and firmware come from sysDescr regex `/^(?<hardware>USP-\S+) (?<version>\S+)/`. The discovery file does not name a serial object.
- Notes: Pull request #14 updates Ubiquiti files. This branch does not change them.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/edgeos-ep.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/unifi-usp.yaml

## APC environmental monitoring unit

- PEN: 318, American Power Conversion Corp.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.318.1.3.8.2` and `1.3.6.1.4.1.318.1.3.8.3`.
- Model OID: `emsIdentProductNumber` `1.3.6.1.4.1.318.1.1.10.3.1.2`. Hardware revision `emsIdentHardwareRev` is `1.3.6.1.4.1.318.1.1.10.3.1.4`. `snmptranslate` resolved instance `.0`.
- Serial OID: `emsIdentSerialNumber` `1.3.6.1.4.1.318.1.1.10.3.1.6`. `snmptranslate` resolved instance `.0` from the stored PowerNet MIB.
- Firmware OID: `emsIdentFirmwareRev` `1.3.6.1.4.1.318.1.1.10.3.1.3`. `snmptranslate` resolved instance `.0`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/aos-emu2.yaml

## Eaton MGE UPS

- sysObjectID: LibreNMS matches `1.3.6.1.4.1.705.1` and excludes sysDescr starting `Eaton ATS`, `Galaxy`, `GALAXY`, or `MGE Galaxy`. IANA lists 705 as Merlin Gerin.
- Model OID: `upsmgIdentModelName` `1.3.6.1.4.1.705.1.1.2`. `snmptranslate` resolved instance `.0`.
- Serial OID: `upsmgIdentSerialNumber` `1.3.6.1.4.1.705.1.1.7`. `snmptranslate` resolved instance `.0` from the stored MG-SNMP-UPS-MIB.
- Firmware OID: `upsmgIdentFirmwareVersion` `1.3.6.1.4.1.705.1.1.4`. `snmptranslate` resolved instance `.0`. LibreNMS discovery also reads UPS-MIB `upsIdentAgentSoftwareVersion`.
- Galaxy UPS units are classified separately by the APC MGE UPS rule on the same sysObjectID plus the Galaxy sysDescr patterns.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/eaton-mgeups.yaml
- Source: E/Eaton/MG-SNMP-UPS-MIB.mib

## D-Link DGS-1250, ZTE ZXDSL, Meraki MX, and Jacarta InterSeptor

- D-Link DGS-1250 sysObjectID: LibreNMS matches `1.3.6.1.4.1.171.10.165.1.1`. Serial is ENTITY-MIB `entPhysicalSerialNum.1`. Firmware is `dEntityExtVersionRuntime.1`. Hardware is sysDescr. Pull request #14 updates D-Link files, so those files were not changed.
- ZTE ZXDSL sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.3902.1004.` and `1.3.6.1.4.1.3902.1015.`. Hardware and firmware come from sysDescr regex `/Version V(?<version>\S+) \S+ (?<hardware>\S+)/`. System temperature is `1.3.6.1.4.1.3902.1004.3.1.2.1.0`. The discovery file does not name a serial object.
- Meraki MX sysDescr: LibreNMS matches `/^Meraki MX/`. Hardware is the full sysDescr. The discovery file does not name a serial object.
- Jacarta InterSeptor sysObjectID: LibreNMS matches `1.3.6.1.4.1.19011.1.3`. IANA lists 19011 as Jacarta Ltd. Temperature column is `1.3.6.1.4.1.19011.1.3.1.1.3.2.1.3`. The discovery file does not name a serial object.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/dlink-dgs1250.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/zxdsl.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/merakimx.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/interseptor.yaml

## Klark Teknik DN9650 and DN9652

- Notes: The DN9650/DN9652 operator manual documents an internal Linux web server for configuration. The manual text checked in this pass does not mention SNMP. No Klark Teknik enterprise number was found in the IANA file checked. No public DN9650 MIB was found.
- Source: https://www.klarkteknik.com/en/products/0606-AAZ
- Source: https://cdn-media.empowertribe.com/94b75d19f10a4fa5b3d3ad912dadc4ac/DN9650_P0AFT_MANUAL_EN.pdf

## NEXO, RCF, and Soundcraft recheck

- NEXO NXAMPmk2 manual checked in this pass does not mention SNMP. Existing NEXO row remains. IANA PEN 3933 is NEXO.
- RCF RDNet manual checked in this pass does not mention SNMP. Existing RCF row remains.
- Soundcraft Vi CobraNet card note remains. The Vi user guide says CobraNet module settings are made through SNMP on that option card. No Soundcraft console MIB was found.
- Source: https://www.nexo-sa.com/wp-content/uploads/NXAMPmk2-User-Manual-Rev02b-EN.pdf
- Source: https://www.rcf.it/en/software
- Source: https://adn.harmanpro.com/product_documents/documents/3998_1594836666/Vi4-Vi6-User-Guide-web_original.pdf

## ServiceNow use

Classify Ericsson 6600 radios on `1.3.6.1.4.1.193.81.1.1.3` and exclude sysDescr `MINI-LINK Traffic Node` when the 6600 rule is required. Classify EdgePower only after `ubntModel` contains `EP-`, and confirm the live sysObjectID before using `1.3.6.1.4.1.10002.1`. Classify APC EMU units on the two recorded sysObjectIDs and read `emsIdentSerialNumber`. Classify Eaton MGE UPS units on `1.3.6.1.4.1.705.1` and read `upsmgIdentSerialNumber`, excluding Galaxy sysDescr strings when the Eaton MGE rule is required.
