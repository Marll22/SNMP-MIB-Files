# RACOM and optical/wireless follow-ups

SNMP identification notes for ServiceNow Discovery.

## RACOM RAy

- PEN: 33555, RACOM s.r.o.
- sysObjectID: LibreNMS detection matches `1.3.6.1.4.1.33555.1.1` for RAy and `1.3.6.1.4.1.33555.4.1` for RAy3. RACOM says RAy3 firmware 1.0.16.0 changed the product OID from 1 to 4.
- Model OID: RAy `productName` `1.3.6.1.4.1.33555.1.1.1.1`. RAy3 `productName` `1.3.6.1.4.1.33555.4.1.1.1`.
- Serial OID: RAy `serialNumber` `1.3.6.1.4.1.33555.1.1.1.2`. RAy3 `serialNumber` `1.3.6.1.4.1.33555.4.1.1.2`. Both are Gauge32.
- Firmware OID: RAy `swVer` `1.3.6.1.4.1.33555.1.1.2.2`. RAy3 `swVer` `1.3.6.1.4.1.33555.4.1.2.2`.
- SNMP versions: RACOM documents SNMPv1 and SNMPv2c
- Notes: Public LibreNMS copies of `RAY-MIB` and `RAY3-MIB` passed `smilint -l 3` with no level 3 errors, compiled with `mibdump`, and resolved with `snmptranslate`. They were committed under `R/RACOM s.r.o`. RACOM says the default community is `mwl-snmp` and that the RAy3 SNMP agent is switched off by default.
- Source: https://github.com/librenms/librenms/tree/master/mibs/ray
- Source: https://www.racom.eu/eng/products/m/ray/app/snmp-ray3/ray3.html
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/ray.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/ray3.yaml

## Alpine Optoelectronics

- PEN: 52326
- sysObjectID: LibreNMS detection matches `1.3.6.1.4.1.52326`
- sysDescr pattern: `/(?<hardware>MSM\S+) .* Serial number (?<serial>\S+) - Firmware version (?<version>\S+)/`
- Serial OID: `alpineTEBISlotSN` `1.3.6.1.4.1.52326.2.1.1.1.6`. LibreNMS reads slot 1 as TDCM and slot 2 as EDFA.
- Firmware OID: `alpineTESBISlotFwVer` `1.3.6.1.4.1.52326.2.1.1.1.4`
- Notes: Repository already stores the Alpine modules under `A/Alpine`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/alpineoe-tdcmedfa.yaml

## Montclair Fiber Optics

- PEN: the stored MIB uses `1.3.6.1.4.1.1385`. IANA assigns 1385 to Softlab GmbH. LibreNMS detection matches sysObjectID regex `^.1.3.6.1.4.1.1385$`.
- Model OID: `devicePartNumber` `1.3.6.1.4.1.1385.1.2`
- Serial OID: `deviceSerialNumber` `1.3.6.1.4.1.1385.1.3`
- Firmware OID: `deviceFirmwareVersion` `1.3.6.1.4.1.1385.1.4`
- Notes: Repository already stores `M/Montclair Fiber Optics/MONTCLAIR-MIB.mib`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/montclair-edfa.yaml

## Fibernet

- PEN: 29003, Fibernet International
- sysObjectID: LibreNMS detection matches `1.3.6.1.4.1.29003.2.44.1`
- Other useful OIDs: `identityMux4` `1.3.6.1.4.1.29003.2.44.1.1.1` is described as serial number, product code, hardware version, and software version in one string.
- Notes: Repository already stores `F/FiberNet/XMUX4-PLUS.mib`.
- Source: F/FiberNet/XMUX4-PLUS.mib

## IFOTEC

- PEN: 21362
- sysObjectID: LibreNMS detection matches `1.3.6.1.4.1.21362`
- Model OID: `ifoSysDescr` `1.3.6.1.4.1.21362.101.1.2.1.9`
- Serial OID: `ifoSysSerialNumber` `1.3.6.1.4.1.21362.101.1.2.1.5`
- Firmware OID: `ifoSysFirmware` `1.3.6.1.4.1.21362.101.1.2.1.7`
- Notes: Repository already stores IFOTEC modules under `I/Ifotec`.
- Source: OID/I/Ifotec/OIDS.csv

## Mimosa, Rajant, Tachyon, Deliberant, Tait, and Kymata

- Mimosa PEN 43356. LibreNMS detection matches `1.3.6.1.4.1.43356`. Serial `mimosaSerialNumber` `1.3.6.1.4.1.43356.2.1.2.1.2`. Firmware `mimosaFirmwareVersion` `.2.1.2.1.3`. Modules already stored under `M/Mimosa`.
- Rajant PEN 34861. LibreNMS detection matches `1.3.6.1.4.1.34861.1.1`. Serial `serialNumber` `1.3.6.1.4.1.34861.1.1`. Module already stored under `R/Rajant`.
- Tachyon PEN 57344. LibreNMS detection matches prefix `1.3.6.1.4.1.57344`. Model `deviceModel` `1.3.6.1.4.1.57344.1.3.1`. Serial `deviceSerialNo` `.1.3.2`. Firmware `firmwareVersion` `.1.3.4`. Module already stored under `T/Tachyon Networks`.
- Deliberant PEN 32761. LibreNMS detection matches sysDescr `Deliberant`. Hardware OID `1.3.6.1.4.1.32761.3.1.1.1.3.0`. Discovery regex `/DLB APC (?<hardware>[^,]+), v(?<version>[\d.-]+\d)/`. Modules already stored under `D/Deliberant`.
- Tait PEN 3570. LibreNMS detection matches `1.3.6.1.4.1.3570.2.2`. sysDescr regex `/Tait Communications, (?<hardware>[^,]+),/`. Serial `rctInfoSerialNumber` `1.3.6.1.4.1.3570.2.2.2.1.2.2.1.1.2`. Firmware `rctInfoFirmwareVersion` `.1.1.4`. Modules already stored under `T/Tait`.
- Kymata PEN 60429. LibreNMS detection matches `1.3.6.1.4.1.60429.1`. Model `productName` `1.3.6.1.4.1.60429.1.1.1`. Serial `serialNumber` `.1.1.4`. Firmware `fwVersion` `.1.1.5`. The stored MIB is under `G/Guglielmo S.r.l/KYMATA-AMP-MIB.mib`. The MIB header says Kymata does not offer a MIB and that this module was created from PDF documentation.
- Source: stored OID indexes and LibreNMS discovery definitions named above

## MRV Communications

- Serial OID: `nbDevIdHardwareSerialUnit` `1.3.6.1.4.1.629.1.50.16.4.3.2`. Board serial is `nbDevIdHardwareSerialBoard` `.4.3.1`.
- Notes: Repository already stores MRV modules under `M/MRV Communications`. PEN 629 is shared with NBase in the stored index.
- Source: OID/M/MRV Communications/OIDS.csv

## ServiceNow use

Classify RACOM on the RAy or RAy3 sysObjectID. Read serial as a Gauge32 value. For Montclair, confirm the live sysObjectID before treating `1.3.6.1.4.1.1385` as Montclair, because IANA assigns that enterprise number to Softlab GmbH. For Fibernet, parse `identityMux4` only after a walk shows the serial and version fields in that string.
