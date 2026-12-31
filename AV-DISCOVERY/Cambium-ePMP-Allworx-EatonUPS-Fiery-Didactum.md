# Cambium ePMP and cnMatrix, Allworx, Eaton UPS, Fiery, Didactum, BTI, Cisco WAP, AXIS cameras, and Airconsole

SNMP identification notes for ServiceNow Discovery. Modules named here are already stored unless noted. Cisco satellite receiver identity is already recorded on the Scientific Atlanta / Cisco PowerVu row.

## Cambium ePMP

- PEN: 17713, Cambium Networks Limited.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.17713.21`.
- Serial OID: `cambiumEPMPMSN` `1.3.6.1.4.1.17713.21.1.1.31`. LibreNMS reads instance `.0`.
- Firmware OID: `cambiumCurrentuImageVersion` `1.3.6.1.4.1.17713.21.1.1.17`. LibreNMS reads instance `.0`.
- Model OID: LibreNMS ePMP discovery does not name a model object.
- Notes: ePMP radios are used for venue and campus wireless links. Stored `CAMBIUM-PMP80211-MIB` defines the serial and firmware objects.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/epmp.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/epmp.yaml
- Source: OID/C/Cambium/OIDS.csv

## Cambium cnMatrix

- PEN: 17713.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.17713.24`.
- Model OID: `lldpXMedLocModelName` `1.0.8802.1.1.2.1.5.4795.1.2.7`. LibreNMS reads instance `.0`.
- Serial OID: `lldpXMedLocSerialNum` `1.0.8802.1.1.2.1.5.4795.1.2.5`. LibreNMS reads instance `.0`.
- Firmware OID: `lldpXMedLocSoftwareRev` `1.0.8802.1.1.2.1.5.4795.1.2.4`. LibreNMS reads instance `.0`.
- Notes: stored `LLDP-EXT-MED-CAMBIUM-MIB` is under `I/IEEE`. The IEEE OID index records those objects.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/cnmatrix.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/cnmatrix.yaml
- Source: OID/I/IEEE/OIDS.csv

## Allworx

- PEN: 38516, Allworx.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.38516.2.`. A LibreNMS recording of Allworx Connect 731 uses sysObjectID `1.3.6.1.4.1.38516.2.5.1.0` and sysDescr `Allworx Connect 731`.
- Model OID: LibreNMS reads sysDescr `1.3.6.1.2.1.1.1.0`.
- Serial OID: the older LibreNMS poller read sysName `1.3.6.1.2.1.1.5.0`. The same recording returned a blank sysName, so confirm the live value before using it as a serial.
- Firmware OID: LibreNMS reads APPLICATION-MIB `applVersion` `1.3.6.1.2.1.27.1.1.4.1`. The recording returned `8.3.5.4`.
- Notes: no Allworx MIB file is stored in this repository. No public Allworx MIB was retrieved in this pass.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/allworx_voip.yaml
- Source: https://github.com/librenms/librenms/blob/master/tests/snmpsim/allworx_voip.snmprec

## Eaton UPS

- PEN: 534, Eaton Corporation.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.534.1` with sysDescr `ConnectUPS Web/SNMP Card`, and also matches `1.3.6.1.4.1.534.2`.
- Model OID: `xupsIdentModel` `1.3.6.1.4.1.534.1.1.2`. LibreNMS reads instance `.0`.
- Serial OID: LibreNMS reads UPS-MIB `upsIdentName.0` and captures the value after `ID:`. Stored XUPS-MIB also defines `xupsIdentSerialNumber` `1.3.6.1.4.1.534.1.1.6`.
- Firmware OID: `xupsIdentSoftwareVersion` `1.3.6.1.4.1.534.1.1.3`. LibreNMS reads instance `.0`.
- Notes: Eaton UPS units power AV racks. XUPS-MIB is stored under `E/Eaton`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/eatonups.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/eatonups.yaml
- Source: OID/E/Eaton/OIDS.csv

## Fiery

- PEN: 2136, Electronics For Imaging, Inc.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.2136.2.`. BMC Discovery lists Fiery E100 as `1.3.6.1.4.1.2136.2.25`. ManageEngine lists EFI Fiery as `.1.3.6.1.4.1.2136.2.2`.
- Model OID: LibreNMS reads HOST-RESOURCES-MIB `hrDeviceDescr.1`.
- Serial OID: LibreNMS reads Printer-MIB `prtGeneralSerialNumber.1` `1.3.6.1.2.1.43.5.1.1.17.1`.
- Notes: EFI documents Printer MIB support on Fiery servers. An EFI community report says an EXi controller moved to another printer can keep returning the previous printer serial. No Fiery MIB file is stored here.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/fiery.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/fiery.yaml
- Source: https://docs.helixops.ai/bin/IT-Operations-Management/Discovery/BMC-Discovery/Configipedia/What-you-can-discover/Supported-SNMP-Devices/EFI-1/
- Source: https://efi.my.site.com/community/s/article/Supported-MIB

## Didactum

- PEN: 46501, Didactum Security GmbH.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.46501`.
- Model OID: `systemDevType` `1.3.6.1.4.1.46501.1.7.1`.
- Serial OID: module serial column `ctlUnitModuleSN` `1.3.6.1.4.1.46501.1.1.1.3`. The stored index types that column as Integer32.
- Firmware OID: `systemFirmware` `1.3.6.1.4.1.46501.1.7.2`. LibreNMS reads instance `.0`.
- Notes: Didactum environment monitors are used in equipment rooms. `DIDACTUM-SYSTEM-MIB` is stored under `D/Didactum Security`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/didactum.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/didactum.yaml
- Source: OID/D/Didactum Security/OIDS.csv

## BTI SA-800

- PEN used by the stored MIB: 30005. IANA lists 30005 as Raybit Systems korea, Inc. LibreNMS labels the OS BTI SA-800.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.30005.1.7`.
- Model OID: `systemProductName` `1.3.6.1.4.1.30005.1.7.100.1.2.1.1.1.8`. Hardware version `systemHWVersion` is `1.3.6.1.4.1.30005.1.7.100.1.2.1.1.1.4`. LibreNMS reads instance `.0`.
- Serial OID: `fruBaseInfoserialNumber` column `1.3.6.1.4.1.30005.1.7.100.1.1.1.1.1.1.8`. LibreNMS reads instance `.1`.
- Firmware OID: `systemSWVersion` `1.3.6.1.4.1.30005.1.7.100.1.2.1.1.1.5`. LibreNMS reads instance `.0`.
- Notes: BTI modules and the OID index are stored under `B/BTI Systems`. Confirm the live enterprise number because IANA does not list BTI for PEN 30005.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/bti800.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/bti800.yaml
- Source: OID/B/BTI Systems/OIDS.csv

## Cisco wireless access points

- PEN: 9, Cisco.
- sysObjectID: LibreNMS matches prefixes `1.3.6.1.4.1.9.6.1.31.`, `1.3.6.1.4.1.9.6.1.32.`, and `1.3.6.1.4.1.9.6.1.34.`, plus IW9165 and IW9167 values `1.3.6.1.4.1.9.1.3280`, `.3281`, and `.3282`. A second rule matches sysDescr `Cisco Small Business WAP`.
- Model and firmware: LibreNMS parses sysDescr with `/(?<hardware>WAP[\w-]+)( \((?<features>WAP[^)]+)\))?, Version (?<version>[\w.()]+)/`.
- Serial OID: LibreNMS Cisco WAP discovery does not name a serial object. Probe ENTITY-MIB `entPhysicalSerialNum` when the access point populates it.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/ciscowap.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/ciscowap.yaml

## AXIS cameras

- PEN: 368, Axis Communications AB.
- sysDescr pattern: LibreNMS matches `/AXIS .* ((Network|Bullet|PTZ|Dome|Panoramic|Box) Camera|Security Radar|Video (Server|Decoder)|Network Video Encoder|Network Video Intercom|Network Strobe Speaker|Connectivity Hub)/`.
- Model and firmware: LibreNMS parses sysDescr with `/(?<hardware>[^;]+); [^;]+; (?<version>[^;]+)/`.
- Serial OID: LibreNMS reads IF-MIB `ifPhysAddress.2`. The existing AXIS video row records private identity OIDs `1.3.6.1.4.1.368.4.1.100.6.0` for serial.
- Notes: use the private AXIS serial object when it is populated, and treat `ifPhysAddress.2` as a MAC fallback.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/axiscam.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/axiscam.yaml

## Airconsole

- PEN: 14358. IANA lists 14358 as SnapGear Pty Ltd. LibreNMS labels the OS Airconsole Server.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.14358.1`.
- Notes: the local LibreNMS copy has a detection file and no discovery file. No Airconsole MIB is stored here.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/airconsole.yaml

## ServiceNow use

Classify ePMP on `1.3.6.1.4.1.17713.21` and read `cambiumEPMPMSN.0`. Classify cnMatrix on `1.3.6.1.4.1.17713.24` and read `lldpXMedLocSerialNum.0`. Classify Allworx on prefix `1.3.6.1.4.1.38516.2` and use sysDescr as the model. Classify Eaton UPS on `1.3.6.1.4.1.534.1` or `.534.2` and read `xupsIdentSerialNumber` when `upsIdentName` does not contain a serial. Classify Fiery on prefix `1.3.6.1.4.1.2136.2` and read `prtGeneralSerialNumber.1`. Classify Didactum on `1.3.6.1.4.1.46501` and read `systemFirmware.0`. Classify BTI SA-800 on `1.3.6.1.4.1.30005.1.7` and read `fruBaseInfoserialNumber.1`.
