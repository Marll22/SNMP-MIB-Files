# 4RF, Alvarion, Blonder Tongue, and Pico Digital

SNMP identification notes for ServiceNow Discovery. Stored modules were already in the repository. This pass records the identification objects.

## 4RF Aprisa

- PEN: 14817, 4RF
- sysObjectID: not published in the sources checked
- Model OID: not published as a dedicated model object in the objects checked. `fourRFSystemID` `1.3.6.1.4.1.14817.7.1.2.1.1` is a writable system identifier.
- Serial OID: `fourRFSystemSerialNumber` `1.3.6.1.4.1.14817.7.1.2.1.10`. Aprisa XE motherboard serial is `aprisaXEMotherboardSerialNumber` `1.3.6.1.4.1.14817.7.3.1.2.1.13`.
- Firmware OID: `fourRFSystemSoftwareVersion` `1.3.6.1.4.1.14817.7.1.2.1.2`
- MAC OID: not published in the sources checked
- SNMP versions: Aprisa SR+ and SRi manuals say the radios support SNMP v1, v2, and v3.
- Notes: Manuals say MIB files are supplied in the 4RF software pack. The Aprisa XE modules are already stored under `#/4RF Communications`.
- Source: OID/#/4RF Communications/OIDS.csv
- Source: https://cdn.logic-control.com/docs/4RF/Aprisa%20SR+/Aprisa%20SR+%20User%20Manual%201.11.1%20English.pdf

## Alvarion

- PEN: 12394, Alvarion Ltd.
- Serial OID: BreezeAccess VL `brzaccVLSerialNumber` `1.3.6.1.4.1.12394.1.1.1.21`. BreezeMAX access-unit card `rbAuSerialNo` `1.3.6.1.4.1.12394.1.2.2.3.1.1`. BreezeMAX subscriber unit `rbSuSerialNo` `1.3.6.1.4.1.12394.1.2.5.1.1.6`. System MIB `systemSerialNumber` `1.3.6.1.4.1.12394.1.10.5.6.1.1.5`.
- Firmware OID: `brzaccVLRunningSoftwareVersion` `1.3.6.1.4.1.12394.1.1.1.2`
- Notes: Alvarion and RAINBOW modules are already stored under `A/Alvarion`. The RAINBOW serial objects were present in the stored MIB and were added to the OID index in this pass.
- Source: A/Alvarion/RAINBOW-MIB.mib
- Source: OID/A/Alvarion/OIDS.csv

## Blonder Tongue and GX2

- PEN: 26302, Blonder Tongue Laboratories, Inc. GX2 modules use PEN 1166, General Instrument.
- sysObjectID: the FIBT-1310 manual example walk shows `sysObjectID.0` as `enterprises.8072.3.2.10`, the generic net-snmp value. Do not use that value as a Blonder Tongue classifier.
- sysDescr pattern: the same example shows `Linux Blonder Tongue 3.10.14+`.
- Serial OID: GX2 `hfcUnitSerialNumber` `1.3.6.1.4.1.1166.6.1.1.1.1.8`. NSCRTV HFC `commonNESerialNumber` `1.3.6.1.4.1.17409.1.3.1.4` is indexed from the stored NSCRTV modules. The FIBT manual does not print a serial OID.
- Model OID: GX2 `hfcUnitModelNumber` `1.3.6.1.4.1.1166.6.1.1.1.1.6`
- Firmware OID: GX2 `hfcUnitFwVersion` `1.3.6.1.4.1.1166.6.1.1.1.1.5`
- Other useful OIDs: the FIBT manual walk prints `commonInternalTemperature` `1.3.6.1.4.1.17409.1.3.1.13.0`, `otdLaserTemp` `1.3.6.1.4.1.17409.1.6.3.1.8.1`, and `otdOpticalOutputPower` `1.3.6.1.4.1.17409.1.6.3.1.10.1`. IANA assigns 17409 to the National Standardization Committee of Radio and Television, not to Blonder Tongue.
- SNMP versions: the FIBT manual says the transmitter uses SNMP v2.
- Notes: The manual says the transmitter MIB downloads from the device web SNMP tab. No public FIBT MIB file was retrieved. GX2 modules are already stored under `G/Gx2Hfc` and some `I/IETF` paths. NSCRTV optical-transmitter modules are stored under `N/NSCRTV`.
- Source: https://www.blondertongue.com/wp-content/uploads/FIBT-1310-Series_UserManual_651247600.pdf
- Source: OID/G/Gx2Hfc/OIDS.csv
- Source: OID/N/NSCRTV/OIDS.csv

## Pico Digital

- PEN: not confirmed. IANA 7048 is Pico Communications, Inc., which was not shown to be Pico Digital Inc.
- Notes: A PD1000 brochure lists SNMP as an optional protocol through the OM4-SNMP option. No public Pico Digital MIB file or numeric OID was found.
- Source: https://studyres.com/doc/7803929/to-pdf

## ServiceNow use

Use the stored serial OIDs for 4RF, Alvarion, and GX2. For FIBT transmitters, do not classify from the generic net-snmp sysObjectID. Use the printed NSCRTV walk objects only after a live walk confirms that tree.
