# Tycon, Samlex, Riello, SNR OLT, GE UPS, and related venue power devices

SNMP identification notes for ServiceNow Discovery. Modules named here are already stored unless noted. The SNR OLT MIB copies checked in this pass failed `smilint -l 3`, so those objects are indexed from the LibreNMS MIB and discovery files rather than committed as a new `.mib`. Pull request #14 updates the Biamp Devio MIB and OID index, so this branch does not change those files.

## Tycon Systems TPDIN

- PEN: 45621, Tycon Systems Inc.
- TPDIN2 sysObjectID: LibreNMS matches `1.3.6.1.4.1.45621.2`.
- TPDIN2 model OID: `name` `1.3.6.1.4.1.45621.2.1.1`. LibreNMS reads instance `.0`. `snmptranslate` resolved that instance.
- TPDIN2 firmware OID: `version` `1.3.6.1.4.1.45621.2.1.2`. LibreNMS reads instance `.0`. `snmptranslate` resolved that instance.
- TPDIN3 sysObjectID: LibreNMS matches `1.3.6.1.4.1.45621.3`.
- TPDIN3 model OID: `model` `1.3.6.1.4.1.45621.3.1.1`. LibreNMS reads instance `.0`. `snmptranslate` resolved that instance.
- TPDIN3 firmware OID: `firmwareVersion` `1.3.6.1.4.1.45621.3.1.2`. LibreNMS reads instance `.0`. `snmptranslate` resolved that instance.
- Serial OID: LibreNMS discovery does not name a serial object. The stored TPDIN2 and TPDIN3 modules checked in this pass do not define a serial object.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/tpdin.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/tpdin3.yaml
- Source: `OID/T/Tycon Systems/OIDS.csv`

## Samlex inverter

- PEN: 49075, Samlex America Inc.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.49075`.
- Model OID: `model` `1.3.6.1.4.1.49075.1.1.1`. LibreNMS reads instance `.0`. `snmptranslate` resolved that instance.
- Firmware OID: `version` `1.3.6.1.4.1.49075.1.1.2`. LibreNMS reads instance `.0`. `snmptranslate` resolved that instance.
- Serial OID: LibreNMS discovery does not name a serial object. The stored Samlex module checked in this pass does not define a serial object.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/samlex.yaml
- Source: `OID/S/Samlex/OIDS.csv`

## Riello NetMan Plus

- PEN: 5491. IANA lists 5491 as UPS Manufacturing. LibreNMS labels the OS NetMan Plus and uses mib_dir riello.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.5491.` or sysDescr starting `NetMan` and containing `plus`.
- Firmware OID: LibreNMS reads UPS-MIB `upsIdentUPSSoftwareVersion.0`.
- Serial OID: the stored Riello index records `nSerialNumber` `1.3.6.1.4.1.5491.6.8.4`. `snmptranslate` resolved instance `.0`. LibreNMS discovery does not name that object.
- Model OID: the stored Riello index records `rupsIdentModel` `1.3.6.1.4.1.5491.10.1.1.2`. LibreNMS discovery uses the sysDescr string as hardware.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/netmanplus.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/netmanplus.yaml
- Source: `OID/R/Riello/OIDS.csv`

## SNR OLT

- PEN: 65268. IANA lists 65268 as SHENZHEN FOCUSCOM TECHNOLOGIES CO.,LTD. LibreNMS labels the OS SNR OLT.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.65268.1.3.34.`.
- Model OID: LibreNMS reads `productName.0`. The LibreNMS SNR `GBNPlatformOAM-MIB` resolved that instance as `1.3.6.1.4.1.65268.1.2.1.1.2.15.0`.
- Serial OID: LibreNMS reads `prodSerialNo.0`. `snmptranslate` against the LibreNMS SNR MIB resolved `1.3.6.1.4.1.65268.1.2.1.1.2.19.0`.
- Firmware OID: LibreNMS reads `softwareVersion.0`. `snmptranslate` resolved `1.3.6.1.4.1.65268.1.2.1.1.2.2.0`.
- Notes: the LibreNMS SNR copies of `GBNPlatformOAM-MIB` and `NGPON-MIB` failed `smilint -l 3`. The repository already stores a Generic `NGPON-MIB` and a Focuscom OID index. Those MIB files were not replaced in this pass.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/snr-olt.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/snr-olt.yaml

## GE Digital Energy UPS

- PEN: 818, IMV Victron bv. LibreNMS labels the OS GE Digital Energy UPS.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.818.1.100.1.1`.
- Model OID: the stored IMV index records `upsIdentModel-gen` `1.3.6.1.4.1.818.1.1.10.1.2`.
- Serial OID: the stored IMV index records `upsIdentUPSSerialNumber-gen` `1.3.6.1.4.1.818.1.1.10.1.7`. A Zabbix template reads instance `.0`.
- Firmware OID: the stored IMV index records `upsIdentUPSSoftwareVersion-gen` `1.3.6.1.4.1.818.1.1.10.1.3`.
- Notes: `snmptranslate` did not resolve the GE-SINGLEUPS names because that module failed to adopt. No LibreNMS discovery file was present in the local copy checked. RFC 1628 compatibility is enabled in the detection file.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/ge-ups.yaml
- Source: `OID/I/IMV Victron bv/OIDS.csv`

## Voltronic ATS

- PEN used by the stored MIB: 21111. IANA lists 21111 as Datalogic S.p.A. The existing Orvaldi row records that the stored Voltronic modules use 21111.
- sysObjectID: LibreNMS matches `0.0` with sysDescr starting `RTCS ` and then requires `1.3.6.1.4.1.21111.1.4.1.2.0` to equal `97`.
- Model OID: `atsIdModelName` `1.3.6.1.4.1.21111.1.4.1.3`. LibreNMS reads instance `.0`. `snmptranslate` resolved that instance.
- Firmware OID: `atsIdFWVersion` `1.3.6.1.4.1.21111.1.4.1.6`. LibreNMS reads instance `.0` and strips a leading `VERFW:`. `snmptranslate` resolved that instance.
- Serial OID: the stored Voltronic index records `atsIdSerialNumber` `1.3.6.1.4.1.21111.1.4.1.4`. LibreNMS discovery omits serial because the comment says the serial OID is always all zeros on these cards.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/voltronic-ats.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/voltronic-ats.yaml

## Digital Loggers, FS PDU, and MegaTec NetAgent

- Digital Loggers: LibreNMS matches an empty sysObjectID and then requires ENERGY-OBJECT-MIB `1.3.6.1.2.1.229.0.1.0` to equal `1`. Discovery does not name model, serial, or firmware objects. Relay state uses `eoPowerAdminState` column `1.3.6.1.2.1.229.1.2.1.8`.
- FS monitored PDU: LibreNMS matches sysObjectID `1.3.6.1.4.1.30966` or sysDescr `net-pdu`. IANA lists 30966 as SHENZHEN CLEVER ELECTRONIC CO.,LTD. Discovery does not name a serial object. Voltage is `1.3.6.1.4.1.30966.10.3.2.1.0`.
- MegaTec NetAgent II: LibreNMS matches sysObjectID `1.3.6.1.4.1.935` and excludes `1.3.6.1.4.1.935.10`. IANA lists 935 as Phoenixtec Power Co., Ltd. Model is UPS-MIB `upsIdentModel.0`. Firmware is UPS-MIB `upsIdentAgentSoftwareVersion.0`. Discovery does not name a serial object.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/digital-loggers.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/fs-net-pdu.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/netagent2.yaml

## Biamp Tesira serial command

- PEN: 44457, Biamp Systems.
- Serial command: the Tesira text protocol documents `DEVICE get serialNumber`. The published example returns `+OK "value":"01842224"`.
- Model and firmware commands: `DEVICE get deviceInfo` returns deviceModel, deviceRevision, serialNumber, firmwareVersion, and ipAddress. `DEVICE get version` returns firmware version.
- Notes: Devio SNMP serial remains `1.3.6.1.4.1.44457.1.1.8`. No Tesira SNMP serial OID was published in the sources checked. A third-party monitoring page says Tesira SNMP covers reachability, fault status, and temperature.
- Source: https://tesira-help.biamp.com/System_Control/Tesira_Text_Protocol/Attribute_tables/Service_Addresses/Device.html
- Source: https://downloads.biamp.com/assets/docs/default-source/control/tesira_text_protocol_v4-2_jan22.pdf

## Extron VN-Matrix OID note

- A VN-Matrix firmware note says the SNMP object identifier was changed to Extron OID 18026. The note does not publish a numeric sysObjectID or a serial OID.
- Source: https://kipdf.com/vnm-recorder-new-firmware-revision-vnrecorderv520targz-introduction_5b151ba77f8b9a35598b4605.html

## ServiceNow use

Classify Tycon TPDIN2 on `1.3.6.1.4.1.45621.2` and read `name.0` and `version.0`. Classify Samlex on `1.3.6.1.4.1.49075` and read `model.0`. Classify SNR OLT on prefix `1.3.6.1.4.1.65268.1.3.34` and read `prodSerialNo.0` after a walk confirms that object. Classify GE UPS on `1.3.6.1.4.1.818.1.100.1.1` and read `upsIdentUPSSerialNumber-gen.0`. For Tesira, collect serial with `DEVICE get serialNumber` when no SNMP serial OID is published.
