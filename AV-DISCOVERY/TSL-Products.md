# TSL Products

SNMP identification notes for ServiceNow Discovery. Every OID below is taken from the stored `TSL-MIB` and the cited manual.

## MDU12 power distribution

- PEN: 6853, Television Systems Ltd
- Model OID: `mdu12Ident` `1.3.6.1.4.1.6853.3.1`, described as equipment description and version
- Other useful OIDs: `alarmIdent` `1.3.6.1.4.1.6853.2.1`; `mduPowerStatus` `1.3.6.1.4.1.6853.3.5`; `mduVoltage` `1.3.6.1.4.1.6853.3.7`; output current column `mduOutputCurrent` `1.3.6.1.4.1.6853.3.4.1.6`
- Notes: The repository already stores `T/Television Systems/TSL-MIB.mib`. The MIB comment says the 04/04/10 revision added current alarm and new contact details. The MDU12-Pxx manual says the unit sends SNMP traps for GPI changes, fuse failure, temperature threshold, over-current or under-current, and input voltage threshold. The manual points to the supplied SNMP MIB file.
- Source: https://tslproducts.com/wp-content/uploads/Manuals/Power/mdu12-pxx-manual_v5-5.pdf
- Source: `T/Television Systems/TSL-MIB.mib`
