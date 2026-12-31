# Oncam

SNMP identification notes for ServiceNow Discovery. Numeric OIDs below were resolved from the public MIB with `snmptranslate`.

## Evolution 12 cameras

- PEN: 54658. IANA lists Oncam.
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: `modelName` `1.3.6.1.4.1.54658.1.1.3`. Model number family is `modelNumber` `1.3.6.1.4.1.54658.1.1.2`.
- Serial OID: `serialNumber` `1.3.6.1.4.1.54658.1.1.4`. The MIB description says this value is the serial number (MAC address) of the device.
- Firmware OID: `fwVersion` `1.3.6.1.4.1.54658.1.1.5`
- MAC OID: the MIB description of `serialNumber` says the value is the MAC address. Confirm on a walk before treating it as a chassis serial.
- Other useful OIDs: `hostName` `1.3.6.1.4.1.54658.1.1.1`; alarm table `1.3.6.1.4.1.54658.1.3.1`; relay table `1.3.6.1.4.1.54658.1.3.2`.
- SNMP versions: Evolution 12 manual documents SNMP v2 and SNMP v3. C-Series manual documents SNMP v2c or v3 on UDP 161.
- Notes: Evolution 12 firmware zip `EVO-12-V2.3.2-890.zip` includes `ONCAM-MIB-1`. The module passed `smilint -l 3`, compiled with mibdump, and `snmptranslate` resolved serial `1.3.6.1.4.1.54658.1.1.4`. The Evolution 12 manual prints SNMPv2 read community `public` and write community `private`. The same manual prints SNMPv3 username `authOnlyUser` and passphrase `admin123`. C-Series firmware 3.2.2 zip did not contain a MIB file. The C-Series manual still says the ONCAM-MIB module is provided in the firmware package.
- Source: https://www.oncamgrandeye.com/app/uploads/EVO-12-V2.3.2-890.zip
- Source: https://www.oncamgrandeye.com/app/uploads/OG-003720-UM-12-EVO-12-User-Manual.pdf
- Source: https://www.oncamgrandeye.com/app/uploads/OG-005549-UM-13-C-SERIES-INSTALLATION-USER-MANUAL-Rev10.pdf
- Source: O/Oncam/ONCAM-MIB.mib

## ServiceNow use

Query model, serial, and firmware under `1.3.6.1.4.1.54658.1.1` only after a walk shows that tree. Treat `serialNumber` as a MAC address until a walk shows otherwise.
