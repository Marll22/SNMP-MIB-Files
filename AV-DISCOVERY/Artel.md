# Artel

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## DigiLink DL4000 and InfinityLink IL6000

- PEN: 4962 for Artel Video Systems, Inc. PEN 139 is registered as Artel and is the tree of the older `ARTEL-MIB` already in the repository.
- sysObjectID: `ARTELVideoSystems-GLOBAL-REG` says `avReg` `1.3.6.1.4.1.4962.3` is the registration point for sysObjectID purposes. It publishes product registration nodes, including `avDigiLink1200EReg` `1.3.6.1.4.1.4962.3.2.2.1`. The MIB does not print a live sysObjectID sample.
- sysDescr pattern: not published in the sources checked
- Model OID: DL4000 `shelfModel` `1.3.6.1.4.1.4962.2.4.1.1.2.1.2`. IL6000 `ilshelfModel` `1.3.6.1.4.1.4962.2.5.1.1.2.1.2`.
- Serial OID: DL4000 `serialNumber` column `1.3.6.1.4.1.4962.2.4.1.1.2.1.30.1.4`. IL6000 `ilserialNumber` column `1.3.6.1.4.1.4962.2.5.1.1.2.1.30.1.4`.
- Firmware OID: DL4000 `firmwareRevision` column `1.3.6.1.4.1.4962.2.4.1.1.2.1.30.1.9`. IL6000 `ilfirmwareRevision` column `1.3.6.1.4.1.4962.2.5.1.1.2.1.30.1.9`.
- MAC OID: not published in the sources checked
- Other useful OIDs: DigiLink Manager is documented as an HTTP and SNMPv2 element manager. SMART module objects are in `ARTEL-SMARTV2-MIB` under `1.3.6.1.4.1.4962.2.4.1.1.2.1.2000`.
- SNMP versions: SNMPv2 is named on the DigiLink Manager product page.
- Notes: Official DigiLink and InfinityLink MIB zips dated 2022-06-17 contain the same four modules. The vendor `ARTELVideoSystems-GLOBAL-REG` used `Integer32` without importing it and placed textual conventions before `MODULE-IDENTITY`. The committed copy adds the `Integer32` import and moves `MODULE-IDENTITY` ahead of the textual conventions. After that change, all four modules passed `smilint -l 3`, compiled with pysmi, and resolved with `snmptranslate`. The older CrossStream MIB remains under `C/Crossstream` on the same PEN 4962.
- Source: https://www.artel.com/support/firmware-updates/
- Source: https://www.artel.com/media-transport-products/snmp-http-element-management-system/
- Source: A/Artel/ARTELVIDEOSYSTEMS-GLOBAL-REG.mib, ARTEL-DL4000-MIB.mib, ARTEL-IL6000-MIB.mib, ARTEL-SMARTV2-MIB.mib

## CrossStream

- PEN: 4962. The stored `CROSSSTREAM-MIB` assigns `artel` to `{ enterprises 4962 }`.
- Model OID: `deviceModelNum` `1.3.6.1.4.1.4962.1.1.3`
- Serial OID: `deviceSerialNum` `1.3.6.1.4.1.4962.1.1.2`
- Firmware OID: `deviceFwVer` `1.3.6.1.4.1.4962.1.1.4`
- Notes: The stored module describes the device group as implemented by every Artel device of that generation. `snmptranslate` could not fully load the module because some table OIDs failed adoption. The identity objects above are the assignments printed in the stored MIB and already indexed in `OID/C/Crossstream/OIDS.csv`. Do not use these CrossStream objects for DigiLink or InfinityLink shelves.
- Source: C/Crossstream/CROSSSTREAM-MIB.mib

## ServiceNow use

Use PEN 4962 for current DigiLink and InfinityLink shelves, and for older CrossStream devices that implement `CROSSSTREAM-MIB`. Use PEN 139 only for devices that implement the older ARTEL-MIB. Read shelf model, serial, and firmware from the matching DL4000 or IL6000 objects after a walk confirms the tree.
