# DekTec

SNMP identification notes for ServiceNow Discovery. Every OID below is taken from the committed MIB or the cited source.

## DTE-31xx networked adapters

- PEN: 27070, DekTec Digital Video B.V.
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: `devType` `1.3.6.1.4.1.27070.3.1.1.2.1`. The MIB describes this as the device type number, with example `DTE-3100`.
- Serial OID: `devSerialNumber` `1.3.6.1.4.1.27070.3.1.1.2.2`
- Firmware OID: `devFirmwareVersion` `1.3.6.1.4.1.27070.3.1.1.2.4`
- MAC OID: not defined in the committed MIBs. The DTE-3100 getting started guide says the front-panel display shows the MAC address.
- Other useful OIDs: hardware revision `devHardwareRevision` `1.3.6.1.4.1.27070.3.1.1.2.3`; internal temperature in tenths of a degree Celsius `tmpTemperature` `1.3.6.1.4.1.27070.3.1.1.1.1`; display name `devDisplayName` `1.3.6.1.4.1.27070.3.1.1.2.6`. Product MIB roots are `DTE-ASI-MIB` `1.3.6.1.4.1.27070.3.2`, `DTE-QAMMOD-MIB` `1.3.6.1.4.1.27070.3.3`, and `DTE-S2-RX-MIB` `1.3.6.1.4.1.27070.3.4`.
- SNMP versions: the DTE-3120 leaflet lists SNMP v2c. The DTE-3114 manual documents an SNMP agent and does not name the version.
- Notes: Official zips are published on the product pages: `DTE-MIB.zip` on DTE-3100, DTE-3114, DTE-3120, and DTE-3137; `DTE-ASI-MIB.zip` on DTE-3100 and DTE-3120; `DTE-QAMMOD-MIB.zip` on DTE-3114; `DTE-S2-RX-MIB.zip` on DTE-3137. `DTE-MIB` last updated `201610270800Z`. The other three modules last updated `201302180800Z`. The vendor `DTE-MIB` used SMIv1 type `Integer` for `devReboot`. The committed copy changes that syntax to `Integer32`. After that change, `smilint -l 3` reported only the missing-revision warning on each module, pysmi compiled all four modules, and `snmptranslate` resolved `devSerialNumber`, `devFirmwareVersion`, `asi`, `qammod`, and `dvbs2`. The DTE-3114 manual says the SNMP agent is disabled by default, the read community default is `public`, and the write community default is `private`. The DTE-3100 getting started guide says SNMP settings are available only in SMPTE mode, and the default web password is `DteWelcome`. DTE-3100, DTE-3120, and DTE-3137 product pages say those models are obsolete.
- Source: https://www.dektec.com/products/IP/DTE-3114/downloads/DTE-MIB.zip
- Source: https://www.dektec.com/products/IP/DTE-3114/downloads/DTE-QAMMOD-MIB.zip
- Source: https://www.dektec.com/products/IP/DTE-3100/downloads/DTE-ASI-MIB.zip
- Source: https://www.dektec.com/products/IP/DTE-3137/downloads/DTE-S2-RX-MIB.zip
- Source: https://dektec.com/products/IP/DTE-3114/downloads/DTE-3114%20Manual.pdf
- Source: https://www.dektec.com/products/IP/DTE-3100/downloads/DTE-3100%20-%20Getting%20Started%20Guide.pdf
- Source: https://dektec.com/products/IP/DTE-3120/downloads/DTE-3120%20Leaflet.pdf

## ServiceNow use

Query `devType`, `devSerialNumber`, and `devFirmwareVersion` after a walk confirms PEN 27070. Do not invent a sysObjectID until a device walk records `sysObjectID.0`. Enable the SNMP agent before Discovery, because the DTE-3114 manual says the agent is disabled by default.
