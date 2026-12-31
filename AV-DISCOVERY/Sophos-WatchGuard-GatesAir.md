# Sophos, WatchGuard, and GatesAir transmitter identity

SNMP identification notes for ServiceNow Discovery. Pull request #14 adds Sophos, WatchGuard, and Harris transmitter MIB files and OID indexes, so this branch does not add or change those files.

## Sophos XG

- PEN: 2604, Sophos Plc. The PR #14 index also records older SFOS objects under 2064. IANA lists 2064 as Aware, Inc.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.2604.5`.
- Model OID: `sfosDeviceType` `1.3.6.1.4.1.2604.5.1.1.2`. LibreNMS reads instance `.0`.
- Serial OID: LibreNMS reads `sfosDeviceAppKey` `1.3.6.1.4.1.2604.5.1.1.4` instance `.0`. The PR #14 index names that object but the serial use comes from the LibreNMS discovery definition.
- Firmware OID: `sfosDeviceFWVersion` `1.3.6.1.4.1.2604.5.1.1.3`. LibreNMS reads instance `.0`.
- Notes: Sophos UTM detection is separate. LibreNMS matches generic net-snmp `1.3.6.1.4.1.8072.3.2.10` with sysDescr regex `/^Linux \S+ [0-9\-.]{1,19}\.g[a-f\d]{7}(\.|-smp64)/`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/sophos-xg.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/sophos-xg.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/sophos.yaml
- Source: pull request #14 `OID/S/Sophos/OIDS.csv`

## WatchGuard Fireware

- PEN: 3097, WatchGuard Technologies Inc.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.3097.1.4` and `1.3.6.1.4.1.3097.1.5`. The PR #14 index names those products `fbXSeries` and `xtmSeries`.
- sysDescr pattern: LibreNMS discovery regex captures the full sysDescr as hardware.
- Firmware OID: `wgSoftwareVersion` `1.3.6.1.4.1.3097.6.3.1`.
- Serial OID: the PR #14 index records HA peer serial `wgHAPeerSerialNumber` `1.3.6.1.4.1.3097.6.6.2.1`. That object is the peer serial, not confirmed as the local chassis serial. LibreNMS Fireware discovery does not define a serial field.
- Notes: WatchGuard modules and the WatchGuard OID index are on pull request #14.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/fireware.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/fireware.yaml
- Source: pull request #14 `OID/W/WatchGuard/OIDS.csv`

## GatesAir and Harris transmitter base MIB

- GatesAir PEN: 43768, GatesAir, Inc. The transmitter base MIB on pull request #14 uses Harris enterprise 290. IANA lists 290 as L3Harris Corporation.
- Model OID: PR #14 `HARRIS-TX-BASE-MIB` index records `modelNumber` `1.3.6.1.4.1.290.9.2.1.1.5.4.2`. The MIB describes it as the model short name. Device name `deviceName` is `1.3.6.1.4.1.290.9.2.1.1.5.4.1`.
- Serial OID: the PR #14 Harris TX base index checked in this pass does not list a chassis serial object.
- Other useful OIDs: forward power `outForwardPower` and reflected power `outReflectedPower` are defined in the same MIB.
- Notes: a local copy named `TX-BASE-MIB-101126.txt` is the Harris `HARRIS-TX-BASE-MIB` revision dated 26 Nov 2010. Pull request #14 already stores `H/Harris/HARRIS-TX-BASE-MIB.mib`, so this branch does not add that file. The Flexiva training note still says GatesAir-named MIB files are on the customer portal.
- Source: pull request #14 `H/Harris/HARRIS-TX-BASE-MIB.mib`
- Source: pull request #14 `OID/H/Harris/OIDS.csv`
- Source: https://www.gatesair.com/documents/products/broch-flexiva-high-power-jd-05232024.pdf

## ServiceNow use

Classify Sophos XG on `1.3.6.1.4.1.2604.5` and read device type, app key, and firmware. Classify WatchGuard on `1.3.6.1.4.1.3097.1.4` or `.1.5` and read `wgSoftwareVersion`. For GatesAir transmitters that implement the Harris base MIB, read `modelNumber` and do not treat the Harris enterprise number as the GatesAir PEN.
