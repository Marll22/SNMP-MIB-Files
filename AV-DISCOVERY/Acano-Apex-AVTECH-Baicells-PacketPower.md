# Acano, Apex Lynx, AVTECH, Baicells, and Packet Power

SNMP identification notes for ServiceNow Discovery. Modules named here are already stored, except where noted.

## Cisco Acano

- sysObjectID: LibreNMS matches net-snmp sysObjectID `1.3.6.1.4.1.8072.3.2.10` with sysDescr `Acano`.
- sysDescr pattern: LibreNMS discovery regex `Acano Server (?<version>[^,]+)`.
- Notes: Do not classify Acano on PEN 8072 alone. Cisco collaboration endpoints under PEN 5596 are documented separately.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/acano.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/acano.yaml

## Trango Apex Lynx

- PEN: 5454, Trango Networks, LLC.
- sysDescr pattern: LibreNMS matches regex `^Apex Lynx`.
- Firmware OID: `sysOSVer` `1.3.6.1.4.1.5454.1.80.1.1.2`. LibreNMS reads instance `.0`.
- Serial OID: Apex system serial `sysSerialID` `1.3.6.1.4.1.5454.1.60.1.4.2`. The stored MIB syntax is INTEGER.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/apex-lynx.yaml

## AVTECH Room Alert

- PEN: 20916, AVTECH Software, Inc.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.20916.1` and a fallback of `1.3.6.1.4.1.20916`.
- Model and firmware: LibreNMS parses sysDescr. One regex captures hardware and a `v` version.
- Serial OID: Room Alert 26W wireless sensor serial example `wish-1-serial-num` `1.3.6.1.4.1.20916.1.4.1.4.1.2`. A chassis serial object was not confirmed in this pass.
- Notes: Room Alert sensors are used in equipment rooms that also hold AV gear.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/avtech.yaml

## Baicells CPE

- PEN: 53058, Baicells.
- sysDescr pattern: LibreNMS matches `BaiCPE`.
- Model OID: `HardwareVersion` `1.3.6.1.4.1.53058.2.1.7`. LibreNMS reads instance `.0`.
- Serial OID: `SerialNumber` `1.3.6.1.4.1.53058.2.1.6`. LibreNMS reads instance `.0`.
- Firmware OID: `SoftwareVersion` `1.3.6.1.4.1.53058.2.1.8`. LibreNMS reads instance `.0`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/baicells-od04.yaml

## Packet Power

- PEN: 33688, Packet Power.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.33688`.
- Serial OID: not defined in the stored EG4 index.
- Other useful OIDs: readings value column `1.3.6.1.4.1.33688.4.1.1.12`. Units column `1.3.6.1.4.1.33688.4.1.1.13`.
- Notes: Packet Power gateways monitor rack power and environment.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/packetpower-eg.yaml

## ServiceNow use

Classify Acano only when sysDescr contains `Acano` and the sysObjectID is the net-snmp value. Classify Apex Lynx from the sysDescr prefix and read `sysOSVer`. Classify Room Alert on PEN 20916. Classify Baicells CPE from sysDescr `BaiCPE` and read `SerialNumber`. Classify Packet Power on PEN 33688.
