# Rack PDU follow-ups

SNMP identification notes for ServiceNow Discovery. MIB files for these vendors are already in the repository unless noted. Values below are taken from the cited sources and from those MIB objects.

## Eaton ePDU

- PEN: 534
- sysObjectID: BMC Discovery and Datadog list Eaton EPDU as `1.3.6.1.4.1.534.6.6.7`, which is `eatonEpdu` in EATON-EPDU-MIB. BMC also lists Monitored ePDU as `1.3.6.1.4.1.17373`.
- Model OID: `productName` `1.3.6.1.4.1.534.6.6.7.1.2.1.2`
- Serial OID: `serialNumber` `1.3.6.1.4.1.534.6.6.7.1.2.1.4`
- Firmware OID: `firmwareVersion` `1.3.6.1.4.1.534.6.6.7.1.2.1.5`
- Notes: The repository EATON-EPDU-MIB last-updated value is 2010-12-11 and fails `smilint` revision checks. A LibreNMS copy last updated 2023-03-31 failed `smilint` because MODULE-IDENTITY is not the first declaration. Neither replacement was committed. Eaton publishes ePDU G3 firmware and MIB downloads on the firmware page.
- Source: https://docs.helixops.ai/bin/IT-Operations-Management/Discovery/BMC-Discovery/Configipedia/What-you-can-discover/Supported-SNMP-Devices/Eaton/
- Source: https://github.com/DataDog/integrations-core/blob/master/snmp/datadog_checks/snmp/data/default_profiles/eaton-epdu.yaml
- Source: https://www.eaton.com/us/en-us/products/backup-power-ups-surge-it-power-distribution/firmware-downloads.html
- Source: `E/Eaton/EATON-EPDU-MIB.mib`

## Server Technology

- PEN: 1718
- sysObjectID: LibreNMS issue reports list Sentry3 as `1.3.6.1.4.1.1718.3` and Sentry4 as `1.3.6.1.4.1.1718.4`
- Model OID: Sentry4 `st4SystemProductName` `1.3.6.1.4.1.1718.4.1.1.1.1`
- Serial OID: Sentry3 `systemNICSerialNumber` `1.3.6.1.4.1.1718.3.1.2` and `towerProductSN` `1.3.6.1.4.1.1718.3.2.1.1.6`. Sentry4 `st4SystemNICSerialNumber` `1.3.6.1.4.1.1718.4.1.1.1.5` and `st4UnitProductSN` `1.3.6.1.4.1.1718.4.1.2.2.1.4`
- Firmware OID: Sentry3 `systemVersion` `1.3.6.1.4.1.1718.3.1.1`. Sentry4 `st4SystemFirmwareVersion` `1.3.6.1.4.1.1718.4.1.1.1.3`
- Notes: The public Sentry4 MIB last updated 2024-08-19 was downloaded from the Server Technology CDN, passed `smilint -l 3`, compiled with pysmi, and replaced the 2020 repository copy. Server Technology also publishes PRO3X and PRO4X MIB zips.
- Source: https://cdn10.servertech.com/assets/documents/documents/1149/original/Sentry4.mib?1760557556=
- Source: https://www.servertech.com/support/sentry-mib-oid-tree-downloads
- Source: https://github.com/librenms/librenms/issues/8031
- Source: https://mibs.librenms.org/mib/sentry/Sentry3-MIB/

## Geist / Vertiv

- PEN: 21239 for Geist/Vertiv IMD products. Liebert products use PEN 476.
- sysObjectID: BMC Discovery lists Watchdog 100 `1.3.6.1.4.1.21239.5.1`, IMD rPDU `1.3.6.1.4.1.21239.5.2`, IMD rPDU `1.3.6.1.4.1.21239.42.1.52`, IMD-3 `1.3.6.1.4.1.21239.42.1.53`, RCM-O `1.3.6.1.4.1.21239.2`, and RCM-OD `1.3.6.1.4.1.21239.42.1.15`. A NUT issue walk of a Vertiv IMD5 reported sysObjectID `1.3.6.1.4.1.21239.42.1.55` and sysName `Vertiv IMD5`.
- Model OID: Vertiv API spec lists `productModelNumber` `1.3.6.1.4.1.21239.5.2.1.8.0`
- Serial OID: Vertiv API spec lists `productSerialNumber` `1.3.6.1.4.1.21239.5.2.1.10.0` and `pduMainSerial` `1.3.6.1.4.1.21239.5.2.3.1.1.2`
- Firmware OID: Vertiv API spec lists `productVersion` `1.3.6.1.4.1.21239.5.2.1.2.0`
- MAC OID: `productMacAddress` `1.3.6.1.4.1.21239.5.2.1.4` in the repository GEIST-IMD-MIB. The older IMD MIB index does not include productSerialNumber; confirm that object with a walk on v5 firmware.
- Source: https://docs.helixops.ai/bin/IT-Operations-Management/Discovery/BMC-Discovery/Configipedia/What-you-can-discover/Supported-SNMP-Devices/Geist/
- Source: https://www.vertiv.com/globalassets/products/critical-power/power-distribution/geist-api-specification-api-specifications-sl-70874.pdf
- Source: https://github.com/networkupstools/nut/issues/3264
- Source: `OID/G/Geist/OIDS.csv`

## CyberPower

- PEN: 3808 in the repository CPS-MIB index. Confirm the IANA assignment separately if a classifier needs the registrant name.
- Model OID: ePDU `ePDUIdentModelNumber` `1.3.6.1.4.1.3808.1.1.3.1.5`
- Serial OID: ePDU `ePDUIdentSerialNumber` `1.3.6.1.4.1.3808.1.1.3.1.6`
- Firmware OID: ePDU `ePDUIdentFirmwareRev` `1.3.6.1.4.1.3808.1.1.3.1.3`
- Notes: CyberPower publishes MIB v2.13 on the MIB product page. The product page returned HTTP 405 to an automated download in this pass. The repository already contains CPS-MIB.
- Source: https://www.cyberpowersystems.com/product/software/mib-files/mib/
- Source: `OID/C/CyberPower/OIDS.csv`

## Tripp Lite

- PEN: 850
- Model OID: `tlpDeviceModel` `1.3.6.1.4.1.850.1.1.1.2.1.5`
- Notes: Tripp Lite publishes `https://assets.tripplite.com/firmware/tripplite-mib.zip`. The 2021-05-12 TRIPPLITE-PRODUCTS module in that zip failed `smilint` because SNMPv2-MIB could not be located in this environment and many notifications reference sysUpTime. The newer file was not committed. The repository keeps the 2019-09-27 module.
- Source: https://assets.tripplite.com/firmware/tripplite-mib.zip
- Source: https://assets.tripplite.com/technical-bulletins/snmp-management-of-tripplite-devices-technical-bulletin-en.pdf
- Source: `OID/T/Tripp Lite/OIDS.csv`

## ServiceNow use

Classify these PDUs from the sourced sysObjectID values, then read model, serial, and firmware from the generation-specific identity objects. Walk v5 Geist units before using productSerialNumber, because the older repository IMD MIB index does not list that object.
