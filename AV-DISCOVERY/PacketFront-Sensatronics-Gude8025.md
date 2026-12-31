# PacketFront, Sensatronics, PacketFlux, and Gude EPC 8025

SNMP identification notes for ServiceNow Discovery. PacketFront, Sensatronics, and PacketFlux modules are already stored. Pull request #14 adds `G/Gude/GUDEADS-EPC8025-MIB.mib`, so this branch does not add that file.

## PacketFront / Waystream

- PEN: 9303. IANA lists Waystream AB, formerly PacketFront Network Products AB.
- Model OID: `productName` `1.3.6.1.4.1.9303.4.3.1.1.1`. Platform `productPlatform` `1.3.6.1.4.1.9303.4.3.1.1.9`.
- Serial OID: `productSerialNo` `1.3.6.1.4.1.9303.4.3.1.1.2`.
- Firmware OID: `productFwImageRev` `1.3.6.1.4.1.9303.4.3.1.1.5`. Software image `productSwImageRev` `1.3.6.1.4.1.9303.4.3.1.1.4`.
- Source: OID/P/PacketFront/OIDS.csv

## Sensatronics

- PEN: 16174.
- Model OID: ITTM `unitModel` `1.3.6.1.4.1.16174.1.1.1.1.2`. EM1 `unitModel` `1.3.6.1.4.1.16174.1.1.3.1.2`.
- Serial OID: ITTM `unitSerial` `1.3.6.1.4.1.16174.1.1.1.1.7`. EM1 `unitSerial` `1.3.6.1.4.1.16174.1.1.3.1.7`.
- Firmware OID: ITTM `unitFirmware` `1.3.6.1.4.1.16174.1.1.1.1.5`. EM1 `unitFirmware` `1.3.6.1.4.1.16174.1.1.3.1.5`.
- Notes: Sensatronics environmental monitors are used in equipment rooms that also hold AV gear.
- Source: OID/S/Sensatronics/OIDS.csv

## PacketFlux SiteMonitor

- PEN: 32050, PacketFlux Technologies, Inc.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.32050.1.4` for SiteMonitor Base 3.
- Serial OID: not defined in the stored index.
- Other useful OIDs: voltage sensor value `1.3.6.1.4.1.32050.3.2.1.1.4`. Temperature sensor value `1.3.6.1.4.1.32050.3.2.3.1.4`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/sitemonitor3.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/sitemonitor3.yaml

## Gude EPC 8025

- PEN: 28507.
- Model OID: `epc8025ProdName` `1.3.6.1.4.1.28507.79.1.1.2.1`.
- Serial OID: `epc8025SerialNumber` `1.3.6.1.4.1.28507.79.1.1.2.5`. The MIB says the serial is not available for all devices and production start is 2026. Syntax is Unsigned32.
- Firmware OID: `epc8025FWVersion` `1.3.6.1.4.1.28507.79.1.1.2.2`.
- MAC OID: `epc8025PhysAddress` `1.3.6.1.4.1.28507.79.1.1.2.4`.
- Notes: The MIB file is on pull request #14 and was not copied here.
- Source: pull request #14 `G/Gude/GUDEADS-EPC8025-MIB.mib`

## Sonifex AVN serial note

- AVN-PXH12 handbook says the hostname is `AVN-PXH12-SerialNo`, with a 7-digit serial and leading zeros. Example: `AVN-PXH12-0098765`.
- The handbook lists Serial and SOM Serial as device information fields. A numeric private serial OID was not printed in the pages checked.
- Source: https://sonifex.com/company/logos-images/handbooks/avn-pxh12.pdf

## ServiceNow use

Classify PacketFront from `productSerialNo` and `productName`. Classify Sensatronics from `unitSerial` and `unitModel`. Classify PacketFlux SiteMonitor Base 3 on `1.3.6.1.4.1.32050.1.4`. For Gude EPC 8025, read `epc8025SerialNumber` and `epc8025FWVersion`. For Sonifex AVN-PXH12, the hostname can supply the serial when a private serial OID is not confirmed.
