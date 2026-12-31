# Blackmagic Design

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources.

## Videohub and openGear

- PEN: 66706
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: none found. The Videohub developer manual documents a text protocol on TCP port 9990. Dealer listings name `BMD-SNMP-OG3` for the high-density openGear frame and `BMD-SNMP-OGX` or `SNMP-OGX` for OGx frames. Those listings say the license loads directly to the frame and needs no external gateway.
- SNMP versions: the AVGear `BMD-SNMP-OGX` feature list prints SNMP v1 and v2. A specs block on the same page also prints SNMP v1, v2c, and v3.
- Notes: No Blackmagic MIB file was found. Videohub discovery should not depend on SNMP. A licensed openGear frame may answer under the frame maker enterprise. Ross Video holds PEN 27399. Do not assume a Blackmagic-branded frame returns PEN 66706 without a walk. The December 2014 Blackmagic OpenGear Converters manual does not mention SNMP.
- Sources: https://documents.blackmagicdesign.com/DeveloperManuals/VideohubDeveloperInformation.pdf ; https://muzeekworld.com/products/blackmagic-design-bmd-snmp-og3-snmp-support-license-for-opengear-high-density-modular-frame ; https://www.rossvideo.com/products/signal-processing/opengear/frames-accessories/ogx-frame/ ; https://documents.blackmagicdesign.com/UserManuals/BlackmagicOpenGearManual.pdf

## ATEM production switchers

- PEN: 66706
- Notes: Blackmagic publishes the ATEM Switchers SDK for TCP/IP control. A DataMiner note says the checked ATEM 1 M/E Production Studio 4K datasheet does not support SNMP. No Blackmagic MIB or sysObjectID was found.
- Source: https://www.blackmagicdesign.com/developer/products/atem/sdk-and-software
- Source: https://community.dataminer.services/question/what-type-of-connector-needs-to-be-developed-for-the-blackmagic-atem-1-m-e-production-studio-4k/

## ServiceNow use

Do not add an SNMP classifier for Videohub from these sources. If an openGear frame answers SNMP, identify it from the walk rather than from an unpublished sysObjectID.

## Teranex

- PEN: 66706
- Notes: Teranex developer notes describe a text Ethernet protocol. The checked sources do not describe a Teranex SNMP agent. Do not apply the openGear SNMP license notes to a standalone Teranex processor.
- Source: https://www.easymanua.ls/blackmagicdesign/teranex-series/manual?p=343
