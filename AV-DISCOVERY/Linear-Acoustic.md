# Linear Acoustic

SNMP identification notes for ServiceNow Discovery. Every OID below is taken from the committed MIB or the cited source.

## MT2000

- PEN: 28660, Linear Acoustic Inc.
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: `la-model` `1.3.6.1.4.1.28660.2222.1.1`
- Serial OID: not defined in `LINEAR-ACOUSTIC-MT2000-MIB`
- Firmware OID: `firmware-version` `1.3.6.1.4.1.28660.2222.1.3`. Software version is `software-version` `1.3.6.1.4.1.28660.2222.1.2`.
- MAC OID: not defined in `LINEAR-ACOUSTIC-MT2000-MIB`
- Other useful OIDs: `power-source` `1.3.6.1.4.1.28660.2222.2.1`; `battery-low` `1.3.6.1.4.1.28660.2222.2.2`; `codec` `1.3.6.1.4.1.28660.2222.2.17`. Traps start at `1.3.6.1.4.1.28660.2222.0.10`.
- SNMP versions: not named on the product page. The page lists SNMP monitoring as an option.
- Notes: The public zip `Linear Acousitc MT2000 mib file.zip` contains `LINEAR-ACOUSTIC-MT2000-L17_18168.mib`, module `LINEAR-ACOUSTIC-MT2000-MIB`. The committed copy is `L/Linear Acoustic/LINEAR-ACOUSTIC-MT2000-MIB.mib`. It passed `smilint -l 3`, compiled with mibdump, and `snmptranslate` resolved `la-model`, `software-version`, and `firmware-version`.
- Source: https://telosalliance.com/legacy/linear-acoustic-mt2000
- Source: https://telosalliance-uat.s3.amazonaws.com/public/LA%20Product%20Photos/MT2000%20Assets/Linear%20Acousitc%20MT2000%20mib%20file.zip
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## ARC

- PEN: 28660
- Model OID: `unit` `1.3.6.1.4.1.28660.1.1.1`. The MIB description says this is the unit id.
- Serial OID: not present in the ARC MIB text
- Firmware OID: `unitFirmwareVersion` `1.3.6.1.4.1.28660.1.1.4`
- Other useful OIDs: `powerSupplyOneStatus` `1.3.6.1.4.1.28660.1.2.3`; `cpuFanSpeed` `1.3.6.1.4.1.28660.1.2.7`; `chassisFanSpeed` `1.3.6.1.4.1.28660.1.2.8`; `cpuTemperature` `1.3.6.1.4.1.28660.1.2.9`
- SNMP versions: software 1.2 release notes say SNMP was added in that release.
- Notes: The public zip `LINEAR-ACOUSTIC-ARC-MIB.zip` contains module `LINEAR-ACOUSTIC-ARC-MIB`. The module imports `linearAcousticArcMIB` from `LINEAR-ACOUSTIC-SMI`, which was not in the zip, and the module has no `MODULE-IDENTITY` clause. `smilint -l 3` reported those problems, so the MIB file was not committed. The numeric comments in the vendor file were indexed as web-documented rows. The v1.2 release notes say the SNMP community string is `linear`. The ARC manual says SNMP is enabled under System > IP and that the MIB is downloaded from the product page.
- Source: https://www.telosalliance.com/legacy/linear-acoustic-arc
- Source: https://telosalliance-uat.s3.amazonaws.com/public/LA%20Product%20Photos/ARC/LINEAR-ACOUSTIC-ARC-MIB.zip
- Source: https://device.report/m/9584eec89b935ecc8cee2856606c2ec3a52e6753407e98420ca1a5b12b7e0f43.pdf

## AERO

- PEN: 28660
- Notes: The AERO SNMP addendum says the MIB is served by each unit on HTTP port 7380 as `A1K-MIB.txt`, and that the PC must be on the HTTP whitelist. The addendum documents SNMP Trap v1 and Trap v2c, with two community strings for read-only and two for read/write. Existing AERO alarm OIDs from the public Zabbix template remain in `OID/L/Linear Acoustic/OIDS.csv` under `1.3.6.1.4.1.28660.1000`. A public standalone A1K-MIB file was not retrieved, so the printed MIB was not committed.
- Source: https://manuals.plus/m/711e031fa0f8b85b675907f1ed2c3f934ac013c5b354291d07b6e3c00b81628d
- Source: https://docs.telosalliance.com/docs/using-the-internal-http-server

## ServiceNow use

Classify MT2000 from `la-model` or `software-version` under `1.3.6.1.4.1.28660.2222`. Classify ARC from `unit` or `unitFirmwareVersion` under `1.3.6.1.4.1.28660.1`, and use community `linear` only where the v1.2 notes apply. For AERO, download the MIB from the unit before relying on the Zabbix alarm OIDs.
