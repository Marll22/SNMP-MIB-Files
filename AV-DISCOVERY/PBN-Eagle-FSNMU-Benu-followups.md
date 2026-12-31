# PBN, Panduit Eagle-I, FS NMU, Benu, and related optical and AV follow-ups

SNMP identification notes for ServiceNow Discovery. Modules named here are already stored unless noted. Numeric OIDs below are from the stored indexes, LibreNMS discovery files, and `snmptranslate` where noted.

## PBN

- PEN: 11606. IANA lists 11606 as Pacific Broadbank Networks.
- PBN sysObjectID: LibreNMS matches `1.3.6.1.4.1.11606.10`, `.25`, and `.11`.
- PBN identity: LibreNMS parses sysDescr with regex `Software (hardware) Series Software, Version (version), ... Serial num:(serial)`.
- PBN CP100 sysObjectID: LibreNMS matches `1.3.6.1.4.1.11606.24`.
- PBN CP100 serial OID: LibreNMS reads `1.3.6.1.4.1.11606.24.1.1.4.0`.
- PBN CP100 firmware OID: LibreNMS reads `1.3.6.1.4.1.11606.24.1.1.6.0`.
- PBN CP100 model OID: LibreNMS reads `1.3.6.1.4.1.11606.24.1.1.7.0`.
- Other PBN serial objects in the stored index: `oslam8gSerialNumber` `1.3.6.1.4.1.11606.4.1.2.1`, `mauProductSerialNumber` `1.3.6.1.4.1.11606.6.1.5`, and `serialNum` `1.3.6.1.4.1.11606.7.1.4`.
- Notes: The stored PBN index does not name the CP100 objects. Those numeric OIDs are from the LibreNMS CP100 discovery file. No separate CP100 MIB was found in the LibreNMS PBN MIB directory checked.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/pbn.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/pbn-cp.yaml
- Source: OID/P/PBN/OIDS.csv

## Panduit Eagle-I and Sinetica Hawk

- PEN: 3711, SINETICA. LibreNMS labels the OS Eagle-I and uses mib_dir sinetica.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.3711.24`.
- Model OID: `invUnitName` `1.3.6.1.4.1.3711.24.1.1.99.7`. `snmptranslate` resolved instance `.0`.
- Serial OID: `invSerialNum` `1.3.6.1.4.1.3711.24.1.1.99.11`. `snmptranslate` resolved instance `.0`.
- Hardware revision OID: `invHwRevision` `1.3.6.1.4.1.3711.24.1.1.99.9`.
- Notes: LibreNMS Eagle-I discovery polls temperature and humidity and does not name the inventory serial object. The serial and model OIDs are from the stored Sinetica index. Panduit G5 and EL2P identity remains on the Panduit rows.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/panduit-eagle.yaml
- Source: OID/S/Sinetica/OIDS.csv

## FS network management unit

- PEN: 40989. IANA lists 40989 as GLsun Science and Tech Co.Ltd. LibreNMS labels the OS Network Management Unit and groups it with FS.
- sysObjectID: the LibreNMS detection file lists `1.3.6.1.2.1.1.2`, which is the standard sysObjectID object rather than a product value. Classify with the private identity objects after a walk confirms they respond.
- Model OID: `deviceType` `1.3.6.1.4.1.40989.10.16.20.1`. `snmptranslate` resolved instance `.0`.
- Serial OID: `serialNumber` `1.3.6.1.4.1.40989.10.16.20.15`. `snmptranslate` resolved instance `.0`.
- Firmware OID: `softwareVersion` `1.3.6.1.4.1.40989.10.16.20.13`. `snmptranslate` resolved instance `.0`.
- Notes: `OAP-NMU.mib` is already stored under `F/FS`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/fs-nmu.yaml
- Source: OID/F/FS/OIDS.csv

## Benu, SmartByte, Wiseway, Powercode, and CradlePoint

- Benu PEN: 39406, Benu Networks, Inc. sysObjectID `1.3.6.1.4.1.39406.1`. Serial OID: LibreNMS reads `benuChassisId.0`. The stored index records `benuChassisId` `1.3.6.1.4.1.39406.1.1.1.1.3`. `snmptranslate` did not resolve the instance because the stored chassis MIB has unlinked card objects.
- SmartByte PEN: 56166. sysObjectID `1.3.6.1.4.1.56166`. Serial, model, and firmware use ENTITY-MIB `entPhysicalSerialNum.1`, `entPhysicalModelName.1`, and `entPhysicalSoftwareRev.1`.
- Wiseway: LibreNMS matches sysDescr `Wiseway network adapter`. Model is UPS-MIB `upsIdentModel.0`. Firmware is `upsIdentAgentSoftwareVersion.0`. Discovery does not name a serial object.
- Powercode BMU: LibreNMS matches sysDescr `Powercode BMU`. Discovery does not name a serial object.
- CradlePoint PEN: 20992. sysObjectID prefix `1.3.6.1.4.1.20992.`. Hardware and firmware are parsed from sysDescr `Cradlepoint (hardware), Firmware Version (version)`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/benuos.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/smartbyte.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/wiseway.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/wipipe.yaml

## Powersoft, Atlona, Symetrix, Extron, Crestron, Fujinon, and grandMA3 recheck

- Powersoft UNICA: the 2025 UNICA user guide says the amplifiers support SNMP and that cloud notifications can include model, serial number, and firmware version. The Device Info page shows firmware version and serial number. The stored UNICA MIB still does not define a serial object. The basic UDP protocol `INFO` response includes model, serial, and firmware. The published example is `INFO UNICA-4CH 00345678 1.10.0.7` on UDP 16739.
- Atlona OmniStream: the OmniStream and Velocity manuals show serial number on the Hardware Info page. The OmniStream encoder manual checked in this pass does not mention SNMP. No Atlona PEN or public MIB was found.
- Symetrix: the 2024 product catalog lists iLO port and SNMP support for Server D100. Radius NX control remains TCP/UDP. No Symetrix DSP MIB was found.
- Extron: the FOX matrix manual says Extron-specific MIB files are obtained from Extron support and that the switcher supports SNMPv2c traps. The DXP HD 4K PLUS guide documents SIS firmware queries `Q`, `*Q`, and `0Q`. That guide excerpt did not publish a SIS serial query. No public Extron MIB file was retrieved.
- Crestron: the stored `CRESTRON-SYSTEM-MIB` defines `crestronSysMIBVersion` `1.3.6.1.4.1.3212.6.1.1` and does not define a serial object. A web summary that placed a serial object at that OID does not match the stored MIB.
- Fujinon: CCTV lens catalogs document Pelco-D and C10 serial control. No Fujinon lens MIB was found. Fujifilm projector identity remains on the Fujifilm row.
- grandMA3: the protocol page for grandMA3 2.4 still lists SNMP v1 and v2c on UDP 161 and 162 with public community. No vendor MIB or serial OID was published.
- Source: https://www.powersoft.com/api/media/file/PS_UNICA_UG.pdf
- Source: https://audiobrains.com/data/powersoft/others/unica_udp_protocol_1.0.0.pdf
- Source: https://ts.atlona.com/pdf/manuals/AT-OMNI-11x.pdf
- Source: https://help.malighting.com/grandMA3/2.4/HTML/network_design_protocols.html
- Source: OID/C/Crestron/OIDS.csv

## ServiceNow use

Classify PBN on the sysObjectID values above and parse the PBN sysDescr serial when the regex matches. Read Eagle-I `invSerialNum.0` and FS NMU `serialNumber.0` only after a walk confirms those instances. Do not treat Crestron `1.3.6.1.4.1.3212.6.1.1` as a serial OID.
