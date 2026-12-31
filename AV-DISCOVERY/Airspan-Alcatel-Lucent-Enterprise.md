# Airspan and Alcatel-Lucent Enterprise

SNMP identification notes for ServiceNow Discovery. Pull request #14 adds Airspan modules and updates Nokia AOS chassis modules and the Nokia OID index. This branch does not add or change those files.

## Airspan

- PEN: 989. IANA lists DCL System International, Ltd. The stored Airspan modules on pull request #14 use that enterprise number.
- Model OID: inventory product code column `asMaxCmInventoryProductCode` `1.3.6.1.4.1.989.1.16.1.2.1.11`. Agent inventory description column `asCmnAgentInventoryDescription` `1.3.6.1.4.1.989.1.22.1.3.2.1.9`.
- Serial OID: `asMaxCmInventorySerialNumber` `1.3.6.1.4.1.989.1.16.1.2.1.6`. Agent inventory serial column `asCmnAgentInventorySerialNumber` `1.3.6.1.4.1.989.1.22.1.3.2.1.6`.
- Firmware OID: `asMaxCmInventoryCurrentSwVersion` `1.3.6.1.4.1.989.1.16.1.2.1.10`. Agent current software column `asCmnAgentInventoryCurrentSwVersion` `1.3.6.1.4.1.989.1.22.1.3.2.1.10`. Base station running version column `asMaxBsCmSwRunningVersion` `1.3.6.1.4.1.989.1.16.2.1.4.2.1.15`.
- Notes: Airspan wireless is used for contribution and venue links. Confirm PEN 989 on the device because IANA lists a different registrant name.
- Source: pull request #14 `OID/A/Airspan/OIDS.csv`

## Alcatel-Lucent Enterprise

- PEN: 6486, Alcatel-Lucent Enterprise.
- OmniStack LS sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.6486.800.1.1.2.2.4`.
- Model OID: LibreNMS reads `rlPhdStackProductID.1`.
- Firmware OID: LibreNMS reads `rlPhdUnitGenParamSoftwareVersion.1`.
- Serial OID: BPS serial column `alaChasBpsSerialNum` `1.3.6.1.4.1.6486.801.1.1.1.3.1.1.14.2.1.5`. Power supply serial column `alaChasBpsPowerSupplySerialNum` `1.3.6.1.4.1.6486.801.1.1.1.3.1.1.14.4.1.8`. Probe ENTITY-MIB `entPhysicalSerialNum` when the chassis populates it.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/aos.yaml
- Source: pull request #14 `OID/N/Nokia/OIDS.csv`

## ServiceNow use

Classify Airspan on PEN 989 and read the inventory serial and software version columns. Classify OmniStack LS on the documented sysObjectID prefix and read the RADLAN product and software objects. Read `alaChasBpsSerialNum` or ENTITY-MIB serial for OmniSwitch chassis inventory.
