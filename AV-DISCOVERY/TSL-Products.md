# TSL Products

SNMP identification notes for ServiceNow Discovery. Every OID below is taken from the stored `TSL-MIB` and the cited manual.

## MDU12 power distribution

- PEN: 6853, Television Systems Ltd
- Model OID: `mdu12Ident` `1.3.6.1.4.1.6853.3.1`, described as equipment description and version
- Other useful OIDs: `alarmIdent` `1.3.6.1.4.1.6853.2.1`; `mduPowerStatus` `1.3.6.1.4.1.6853.3.5`; `mduVoltage` `1.3.6.1.4.1.6853.3.7`; output current column `mduOutputCurrent` `1.3.6.1.4.1.6853.3.4.1.6`
- Notes: The repository already stores `T/Television Systems/TSL-MIB.mib`. The MIB comment says the 04/04/10 revision added current alarm and new contact details. The MDU12-Pxx manual says the unit sends SNMP traps for GPI changes, fuse failure, temperature threshold, over-current or under-current, and input voltage threshold. The manual points to the supplied SNMP MIB file.
- Source: https://tslproducts.com/wp-content/uploads/Manuals/Power/mdu12-pxx-manual_v5-5.pdf
- Source: `T/Television Systems/TSL-MIB.mib`

## MPA1 audio monitors

- PEN: 6853
- Notes: the MPA1 installation manual says the monitors can be controlled over Ethernet with a web browser or with SNMP. The checked manual text does not print numeric OIDs or a default community. The stored TSL-MIB covers alarm and MDU12 objects and does not define an MPA1 subtree. Do not classify an MPA1 from `mdu12Ident`.
- Source: https://tslproducts.com/wp-content/uploads/Manuals/Audio/mpa1_installation_and_operation_v17.pdf
- Source: https://tslproducts.com/product/snmp-control-of-the-mpa1-range/

## PD14PMiD power distribution

- PEN: 6853
- Model OID: handbook prints `.1.3.6.1.4.1.6853.3.1` with example identity string `PD14PM-iD-xx-V1.03`. Stored TSL-MIB names that object `mdu12Ident`.
- Other useful OIDs: alarm tree `.1.3.6.1.4.1.6853.2`, temperature `.2.5`, output table `.3.4`. Handbook output index is 1..14.
- Notes: handbook says the unit sends SNMP traps for GPI, fuse, temperature, current, and voltage events. Default IP printed is `192.168.100.235`. Default community was not printed. Confirm the identity string before classifying the unit as an MDU12.
- Source: https://tslproducts.com/wp-content/uploads/Manuals/Power/pd14pmid-operators-manual-iss1-v1_0_5_2.pdf

## PAM-IP and PAM2

- PEN: 6853
- Notes: a 2017 APB report said PAM-IP added SNMP. The current PAM-IP quick start, PAM2 MK2 handbook text, and v3.30/v3.31 release notes checked do not mention SNMP. Firmware zip downloads returned HTTP 403. No PAM MIB or numeric PAM OID was found. Do not classify a PAM unit from `mdu12Ident`.
- Source: https://tslproducts.com/wp-content/uploads/Manuals/Audio/pam-ip-3g-quick-start-guide.pdf
