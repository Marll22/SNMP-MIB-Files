# Grandstream

SNMP identification notes for ServiceNow Discovery. Every OID below is taken from the cited source or from MIB files already in this repository.

## Enterprise numbers

- PEN: 42397, Grandstream Networks, Inc., is the enterprise used by the GXW, HT, and GWN MIB files in this repository.
- The repository copy of `GS-UCM63XX-SNMP-MIB` places `gsobject` at `{ enterprises 12581 }`. IANA assigns 12581 to Naruhodo Solutions. That UCM tree is recorded as printed in the MIB and is not treated as the Grandstream IANA PEN.

## GXW42XX gateways

- PEN: 42397
- sysObjectID: LibreNMS matches net-snmp `1.3.6.1.4.1.8072.3.2.10` only when sysDescr starts with `Linux GXW` and a digit.
- sysDescr pattern: `Linux GXW` followed by a digit.
- Model OID: not published as a dedicated model object. Product nodes include `gxw4216` `1.3.6.1.4.1.42397.1.1.16`, `gxw4224` `.1.1.24`, `gxw4232` `.1.1.32`, `gxw4248` `.1.1.48`, and `gxw4296` `.1.1.96`.
- Serial OID: the GXW MIB does not define a separate serial object. LibreNMS reads `partNo.0.0`. The stored index records `partNo` `1.3.6.1.4.1.42397.1.1.1`.
- Firmware OID: LibreNMS combines `versionCore` `1.3.6.1.4.1.42397.1.1.3.2` and `versionBase` `1.3.6.1.4.1.42397.1.1.3.3`.
- MAC OID: not published in the sources checked
- Other useful OIDs: hook status under `1.3.6.1.4.1.42397.1.1.2.1`
- SNMP versions: Grandstream SNMP guide lists v1, v2, and v3 for GXW42XX firmware 1.0.5.5 or higher. Set is not supported.
- Notes: The SNMP guide says product MIBs are obtained by opening a Grandstream support ticket. The repository already contains `GS-GXW42XX-MIB.mib`.
- Source: https://documentation.grandstream.com/knowledge-base/snmp-guide/
- Source: `G/Grandstream Networks/GS-GXW42XX-MIB.mib`
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/grandstream-gxw.yaml
- Notes follow-up: Pull request #14 updates the Grandstream OID index, so this branch did not change that index.

## GWN access points and switches

- PEN: 42397
- Model OID: `gwnDeviceModel` `1.3.6.1.4.1.42397.1.1.2.1` in `GRANDSTREAM-GWN-PRODUCTS-AP-MIB`. The products MIB uses `1.3.6.1.4.1.42397.1.3.1.1`.
- Firmware OID: `gwnDeviceVersion` `1.3.6.1.4.1.42397.1.1.2.4` on the AP MIB, and `1.3.6.1.4.1.42397.1.3.1.4` on the products MIB
- MAC OID: `gwnDeviceMac` `1.3.6.1.4.1.42397.1.1.2.3` on the AP MIB, and `1.3.6.1.4.1.42397.1.3.1.3` on the products MIB
- Notes: Grandstream published `http://firmware.grandstream.com/GRANDSTREAM-GWN-MIB.my` in the GWN76xx SNMP guide. That URL returned HTTP 404 in this pass. The repository already contains the GWN product MIB set.
- Source: https://www.grandstream.com/hubfs/Product_Documentation/gwn76xx_snmp_guide.pdf
- Source: `OID/G/Grandstream Networks/OIDS.csv`

## GRP260x phones

- PEN: 42397
- sysObjectID: a GLPI agent report for a GRP2604P showed sysObjectID `1.3.6.1.4.1.8072.3.2.10` and sysDescr `Linux grp2604p_devicemac ...`
- sysDescr pattern: the same report showed sysName `grp2604p_devicemac` and sysLocation `GRP`
- Serial OID: the reporter said the phone serial was not present in the walk. `1.3.6.1.4.1.42397.1.1.1.1.0` returned the part number `9620010915B`, not the serial.
- Notes: This is a user walk, not a vendor MIB statement. Classify GRP260x phones from sysDescr and sysName when sysObjectID is the generic Linux value.
- Source: https://github.com/glpi-project/glpi-agent/issues/1241

## UCM63XX

- Serial OID: `sSerialNumber` `1.3.6.1.4.1.12581.2.2.4`
- Firmware OID: `sFirmwareVersion` `1.3.6.1.4.1.12581.2.2.3`
- MAC OID: `sLanMac` `1.3.6.1.4.1.12581.2.3.2`
- Notes: These OIDs come from the repository MIB under enterprise 12581.
- Source: `G/Grandstream Networks/GS-UCM63XX-SNMP-MIB.mib`

## GCC60XX and software UCM

- PEN: the GCC and software UCM modules use enterprise 12581, the same enterprise number as the UCM63XX MIB. IANA lists 12581 as Naruhodo Solutions.
- Serial OID: `sSerialNumber` `1.3.6.1.4.1.12581.2.2.4`.
- Firmware OID: `sFirmwareVersion` `1.3.6.1.4.1.12581.2.2.3`.
- MAC OID: software UCM `sLanMac` `1.3.6.1.4.1.12581.2.3.2`. GCC `sLanMac` `1.3.6.1.4.1.12581.2.3.9`.
- Notes: Pull request #14 adds `GS-GCC60XX-SNMP-MIB.mib`, `GS-SOFTWAREUCM-SNMP-MIB.mib`, the GWN router MIB, and updates the Grandstream OID index. This branch does not change those files.
- Source: pull request #14 `OID/G/Grandstream Networks/OIDS.csv`

## ServiceNow use

Enable SNMP on the phone, gateway, or AP before Discovery. For GWN devices, use the model, version, and MAC objects in the product MIB. For GRP260x phones, do not rely on sysObjectID alone.
