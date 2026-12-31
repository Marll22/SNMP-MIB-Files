# PCS Electronics

SNMP identification notes for ServiceNow Discovery. Every OID below is taken from the committed MIB or the cited source.

## CyberMaxFM and OLED transmitter controllers

- PEN: 65081, PCS Elektronik d.o.o.
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: `pcsDeviceObjectId` `1.3.6.1.4.1.65081.1.1`. The MIB description says the firmware currently returns the string `1.3.6.1.4.1.65081.1.1`.
- Serial OID: not defined in `PCS-ELECTRONICS-MIB`
- Firmware OID: not defined in `PCS-ELECTRONICS-MIB`
- MAC OID: not defined in `PCS-ELECTRONICS-MIB`
- Other useful OIDs: forward power `1.3.6.1.4.1.65081.1.2.1`, reflected power `.1.2.2`, internal temperature `.1.3.1`, external temperature `.1.3.2`, alarm bits `.1.4.1`, frequency kHz `.1.8.1`. Power values are 0.1 W units. Temperatures are 0.1 degC units.
- SNMP versions: the public dashboard README uses SNMPv2c examples. The MIB comments also show a v2c `snmpget`.
- Notes: The official `pcs-electronics/pcs-snmp` repository publishes `dashboard/pcs-electronics.mib` under the MIT license. The committed copy is `P/PCS Electronics/PCS-ELECTRONICS-MIB.mib`. It passed `smilint -l 3`, compiled with pysmi, and `snmptranslate` resolved `pcsDeviceObjectId`, `txForwardPower`, `txInternalTemperature`, and `txFrequencykHz`. The dashboard README says SNMP support requires LCD control panel hardware version 2.xx. Example commands use community `public` for reads and `private` for writes, UDP port 161. The vendor download page lists the SNMP Dashboard for PCS Electronics transmitters.
- Source: https://github.com/pcs-electronics/pcs-snmp
- Source: https://www.pcs-electronics.com/software-download-page/
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## ServiceNow use

Classify from PEN 65081 after a walk confirms `pcsDeviceObjectId` or the power and temperature scalars. Do not treat the MIB description string as a confirmed `sysObjectID` until a device walk records `sysObjectID.0`.
