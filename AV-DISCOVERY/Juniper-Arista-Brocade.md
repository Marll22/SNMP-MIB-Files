# Juniper Junos, Arista EOS, and Brocade Fabric OS

SNMP identification notes for ServiceNow Discovery. Juniper, Arista, and Brocade OID indexes are already stored.

## Juniper Junos

- PEN: 2636, Juniper Networks, Inc.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.2636`. A second rule matches sysDescr `kernel JUNOS` or `kernel Junos`.
- Model OID: `jnxBoxDescr` `1.3.6.1.4.1.2636.3.1.2`.
- Serial OID: `jnxBoxSerialNo` `1.3.6.1.4.1.2636.3.1.3`.
- Hardware revision OID: `jnxBoxRevision` `1.3.6.1.4.1.2636.3.1.4`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/junos.yaml
- Source: OID/J/Juniper/OIDS.csv

## Arista EOS

- PEN: 30065, Arista Networks, Inc.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.30065.1`.
- sysDescr pattern: LibreNMS discovery regex `version (?<version>.+) running on .+ (?<hardware>\S+)$`.
- Serial OID: LibreNMS discovery uses ENTITY-MIB. Probe `entPhysicalSerialNum` `1.3.6.1.2.1.47.1.1.1.1.11`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/arista_eos.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/arista_eos.yaml

## Brocade Fabric OS

- PEN: 1588, Brocade Communications Systems, Inc.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.1588.2.1.1`.
- Model OID: LibreNMS reads ENTITY-MIB `entPhysicalDescr.1`.
- Serial OID: LibreNMS reads `entPhysicalSerialNum.1` and `swSsn.0`. `swSsn` is `1.3.6.1.4.1.1588.2.1.1.1.1.10`. The MIB describes `swSsn` as the soft serial number.
- Firmware OID: `swFirmwareVersion` `1.3.6.1.4.1.1588.2.1.1.1.1.6`. LibreNMS reads instance `.0`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/fabos.yaml
- Source: F/Foundry/SW-MIB.mib

## ServiceNow use

Classify Junos on PEN 2636 and read `jnxBoxSerialNo` and `jnxBoxDescr`. Classify Arista EOS on `1.3.6.1.4.1.30065.1` and parse version and hardware from sysDescr. Classify Fabric OS on `1.3.6.1.4.1.1588.2.1.1` and read `swSsn` or ENTITY-MIB serial.
