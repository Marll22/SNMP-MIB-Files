# Liebert, Chatsworth, Patton SmartNode, Sonus, and NetBotz

SNMP identification notes for ServiceNow Discovery. Modules and OID indexes named here are already stored.

## Liebert

- PEN: 476. IANA lists 476 as Vertiv, formerly Emerson Computer Power. LibreNMS labels the OS Liebert.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.476.1.42`.
- Model OID: LibreNMS reads `lgpAgentDeviceModel` `1.3.6.1.4.1.476.1.42.2.4.2.1.4` instance `.1`, with fallback UPS-MIB `upsIdentModel.0`. Features use `lgpAgentIdentModel` `1.3.6.1.4.1.476.1.42.2.1.2`.
- Serial OID: LibreNMS reads `lgpAgentDeviceSerialNumber` `1.3.6.1.4.1.476.1.42.2.4.2.1.7` instance `.1`. Agent serial `lgpAgentIdentSerialNumber` is `1.3.6.1.4.1.476.1.42.2.1.4`. UPS serial `lcUpsIdentSerialNumber` is `1.3.6.1.4.1.476.1.1.1.1.1.6`.
- Firmware OID: `lgpAgentIdentFirmwareVersion` `1.3.6.1.4.1.476.1.42.2.1.3`. LibreNMS reads instance `.0`.
- Notes: Liebert modules and `OID/L/Liebert/OIDS.csv` are already stored. `snmptranslate` resolved the device model, serial, and firmware objects.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/liebert.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/liebert.yaml

## Chatsworth PDU

- PEN used by the stored MIB: 30932. IANA lists 30932 as Epicenter Inc. LibreNMS labels the OS Chatsworth PDU.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.30932` and also `.0.10.43.6.1.4.1`.
- Model OID: LibreNMS serial field reads `modelCode` `1.3.6.1.4.1.30932.1.1.1.2` instance `.0`. The MIB names that object model code. PDU serial column `cpiPduSerialNum` is `1.3.6.1.4.1.30932.1.10.1.2.10.1.18`.
- Firmware OID: `version` `1.3.6.1.4.1.30932.1.1.1.1`. LibreNMS reads instance `.0`.
- Notes: Chatsworth modules and `OID/C/Chatsworth/OIDS.csv` are already stored. `snmptranslate` resolved `modelCode.0` and `version.0`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/chatsworth-pdu.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/chatsworth-pdu.yaml

## Patton SmartNode

- PEN: 1768, Patton Electronics Company.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.1768.100`.
- Model OID: `productName` `1.3.6.1.4.1.1768.100.1.6`. Hardware release `hwRelease` `1.3.6.1.4.1.1768.100.1.3`. Hardware version `hwVersion` `1.3.6.1.4.1.1768.100.1.4`.
- Serial OID: `serialNumber` `1.3.6.1.4.1.1768.100.1.1`. LibreNMS reads instance `.0`.
- Firmware OID: `swVersion` `1.3.6.1.4.1.1768.100.1.5`. LibreNMS reads instance `.0`.
- Notes: Patton modules and `OID/P/Patton/OIDS.csv` are already stored. SmartNode gateways carry voice and SIP. `snmptranslate` resolved serial, product name, and software version.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/patton-sn.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/patton-sn.yaml

## Sonus and Ribbon SBC

- PEN: 2879 and 177. IANA lists both as Sonus Networks, Inc. LibreNMS labels the OS Ribbon SBC.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.2879.1.9.` and `1.3.6.1.4.1.177.15.1.1.`.
- sysDescr pattern: LibreNMS discovery regex `/^Sonus (?<hardware>SBC \d+) version sbc[_-]V?(?<version>\d[\w.]*-R\d+)/`.
- Serial OID: `sonusNodeShelfStatSerialNumber` `1.3.6.1.4.1.2879.2.1.1.1.1.4.1.3`.
- Notes: Sonus modules and `OID/S/Sonus Networks/OIDS.csv` are already stored. Session border controllers carry SIP for collaboration systems.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/sonus-sbc.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/sonus-sbc.yaml

## NetBotz

- PEN: 5528, NetBotz. LibreNMS firmware discovery also reads APC enterprise object `1.3.6.1.4.1.318.1.4.2.4.1.4.1`.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.5528.100.20.10`.
- Serial OID: `netBotz-dev-serialno` `1.3.6.1.4.1.5528.50.17`. `snmptranslate` resolved instance `.0`.
- Firmware OID: LibreNMS reads `1.3.6.1.4.1.318.1.4.2.4.1.4.1`.
- Notes: NetBotz modules and `OID/N/NetBotz/OIDS.csv` are already stored. These sensors monitor rack temperature and humidity.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/netbotz.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/netbotz.yaml

## ServiceNow use

Classify Liebert on `1.3.6.1.4.1.476.1.42` and read device serial instance `.1`. Classify Chatsworth on `1.3.6.1.4.1.30932`, and confirm the IANA name before treating that PEN as Chatsworth. Classify Patton SmartNode on `1.3.6.1.4.1.1768.100` and read `serialNumber`. Classify Ribbon SBC on the documented prefixes and parse the Sonus sysDescr pattern. Classify NetBotz on `1.3.6.1.4.1.5528.100.20.10` and read `netBotz-dev-serialno`.
