# Optical and wireless transport follow-ups

SNMP identification notes for ServiceNow Discovery. The MIB files named here were already stored before this search. No MIB file was added.

## RADWIN

- PEN: 4458
- sysObjectID: LibreNMS detection matches prefixes `1.3.6.1.4.1.4458.20.3`, `.20.5`, and `.20.6`
- Model OID: `winlink1000OduAdmProductName` `1.3.6.1.4.1.4458.1000.1.1.30`. Product type is `winlink1000OduAdmProductType` `.1.1.1`.
- Serial OID: `winlink1000OduAdmSN` `1.3.6.1.4.1.4458.1000.1.1.29`
- Firmware OID: `winlink1000OduAdmSwRev` `1.3.6.1.4.1.4458.1000.1.1.3`
- Notes: Repository already stores `R/Radwin/RADWIN-MIB-WINLINK1000.mib` and `OID/R/Radwin/OIDS.csv`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/radwin.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/radwin.yaml

## BridgeWave

- PEN: 6080
- sysObjectID: registered radio nodes include `brwaveRadioFE60` `1.3.6.1.4.1.6080.1.2.1`, `brwaveRadioGE60` `.1.2.2`, and `brwaveRadioAR60` `.1.2.3`
- Model OID: `brwaveUnitModel` `1.3.6.1.4.1.6080.2.2`
- Serial OID: `brwaveRadioSn` `1.3.6.1.4.1.6080.2.1`. Baseband, IF, and millimeter-wave serials are `.2.3`, `.2.4`, and `.2.5`.
- Notes: Repository already stores `B/BridgeWave/BRWAVE-RADIO-MIB.mib` and `OID/B/BridgeWave/OIDS.csv`.
- Source: OID/B/BridgeWave/OIDS.csv

## LigoWave

- PEN: 32750
- sysDescr pattern: LibreNMS detection matches `^LigoPTP` and `^LigoDLB`. Discovery uses `/LigoPTP|LigoDLB (?<hardware>[^,]*),? (?<version>v[\d\-.]+\d)/`
- Notes: Repository already stores the LigoWave MIB set under `L/LigoWave`. The stored wireless MIB does not define a serial scalar.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/ligoos.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/ligoos.yaml

## PacketLight

- PEN: 4515
- sysObjectID: LibreNMS detection matches prefix `1.3.6.1.4.1.4515.100.1.` together with sysDescr starting with `PL`
- Model OID: `slEntPhysicalDescr` `1.3.6.1.4.1.4515.1.3.6.1.1.1.2.0`
- Serial OID: `slEntPhysicalSerialNum` `1.3.6.1.4.1.4515.1.3.6.1.1.1.7.0`
- Firmware OID: `slEntPhysicalFirmwareRev` `1.3.6.1.4.1.4515.1.3.6.1.1.1.5.0`
- Notes: Repository already stores PacketLight product modules under `P/PacketLight`. The entity objects LibreNMS reads are defined in `SL-ENTITY-MIB`, which is stored under `S/Smartoptics/SL-ENTITY-MIB.mib` on enterprise tree `1.3.6.1.4.1.4515`. SmartOptics T-Series detection also matches the PacketLight product prefix and excludes a sysDescr starting with `PL`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/packetlight.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/packetlight.yaml

## SmartOptics

- PEN: 30826. T-Series detection uses the PacketLight tree `1.3.6.1.4.1.4515`
- sysObjectID: M-Series `1.3.6.1.4.1.30826.1`. DCP-M `1.3.6.1.4.1.30826.2`. T-Series `1.3.6.1.4.1.4515.100.1.1000` when sysDescr does not start with `PL`.
- sysDescr pattern: M-Series `/Smart[Oo]ptics, (M-Series )?(?<hardware>\S+( [^,]+))(, SmartOS (?<version>\S+))?/`. DCP-M `/Smartoptics, (?<hardware>DCP-M[\d]{1,2}-PAM4(-[\w\+]+)?)/`
- Serial OID: T-Series uses PacketLight `slEntPhysicalSerialNum` `1.3.6.1.4.1.4515.1.3.6.1.1.1.7`
- Notes: Repository already stores SmartOptics modules under `S/Smartoptics`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/smartos.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/smartos-dcp-m.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/smartos-t.yaml

## Pan Dacom Direkt

- PEN: 3652
- sysObjectID: LibreNMS detection matches prefix `1.3.6.1.4.1.3652`
- Model OID: `nmCarrierType` `1.3.6.1.4.1.3652.3.2.1.2`
- Serial OID: `nmCarrierSerialNumber` `1.3.6.1.4.1.3652.3.2.1.13`
- Notes: Repository already stores SPEED modules under `P/Pan Dacom Direkt`. SPEED-NMS supports SNMPv1, v2c, and v3.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/pandacom.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/pandacom.yaml

## MPB Communications

- PEN: 4464
- sysObjectID: LibreNMS detection matches the generic net-snmp value `1.3.6.1.4.1.8072.3.2.10` and then requires `mpbc2RUSNMPAgentVersion` `1.3.6.1.4.1.4464.2.2.12.2.4.0` to contain `MPBC_SNMP`
- Model OID: `mpbc2RUInfoModelNum` `1.3.6.1.4.1.4464.2.2.12.2.2.1.3`
- Serial OID: `mpbc2RUInfoModelSN` `1.3.6.1.4.1.4464.2.2.12.2.2.1.4`
- Notes: Repository already stores `M/MPBC/MPBC-2RU-MIB.mib`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/mpb-srp.yaml

## Solid Optics

- PEN: 51628
- Notes: Repository already stores `S/Solid Optics/SO-MUX-MIB.mib`. The stored index covers EDFA mux gain, power, and temperature. No serial or sysObjectID was recorded in the sources checked.
- Source: OID/S/Solid Optics/OIDS.csv

## Ceragon enrichment

- sysObjectID: LibreNMS CeraOS detection matches prefix `1.3.6.1.4.1.2281`
- Serial OID: IP-10 uses `genEquipUnitIDUSerialNumber` `1.3.6.1.4.1.2281.10.1.2.1`. IP-20 uses inventory serial `genEquipInventorySerialNumber` instance 127, `1.3.6.1.4.1.2281.10.1.2.10.1.1.6.127`.
- Firmware OID: `genEquipMngSwIDUVersionsRunningVersion` `1.3.6.1.4.1.2281.10.4.1.13.1.1.4`
- Source: https://github.com/librenms/librenms/blob/master/LibreNMS/OS/Ceraos.php

## ServiceNow use

Classify RADWIN, BridgeWave, PacketLight, SmartOptics, and Pan Dacom on the sysObjectID values above. Classify LigoWave from sysDescr. Classify MPB only after the agent-version object contains `MPBC_SNMP`, because sysObjectID is the generic net-snmp value.
