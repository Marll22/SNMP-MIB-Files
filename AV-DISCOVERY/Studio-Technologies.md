# Studio Technologies

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources.

## Model 400 and Model 410

- PEN: 26565
- sysObjectID: 1.3.6.1.4.1.26565.4
- sysDescr pattern: not published in the sources checked
- Model OID: productID 1.3.6.1.4.1.26565.4.1.3.1
- Serial OID: serialNum 1.3.6.1.4.1.26565.4.1.3.2
- Firmware OID: systemFirmwareVersion 1.3.6.1.4.1.26565.4.1.3.3
- MAC OID: not published in the sources checked
- Other useful OIDs: hardware version .4.1.3.4, supervisor temperature .4.1.3.8, DC input voltage .4.1.3.9, mains DC voltage .4.1.3.10. Status table columns include card type, SDI status, laser status, optical power, SFP temperature, and card firmware. The agent guide says sysName factory default is "Studio Technologies, Inc." and sysLocation factory default is "Skokie, Illinois USA".
- SNMP versions: not published in the sources checked
- Notes: The public M400-MIB.zip was downloaded from https://studio-tech.com/wp-content/uploads/2018/01/M400-MIB.zip. The module failed smilint and pysmi because of underscore enumeration labels, a SEQUENCE mismatch, and related errors. snmptranslate could not parse it. The MIB file was not committed. Numeric OIDs above were derived from the downloaded MIB assignments and the agent guide sysObjectID. Dante intercom products are controlled with the STcontroller UDP API, not this MIB.
- Source: https://studio-tech.com/wp-content/uploads/2017/12/ag_m400series_1.pdf
- Source: https://studio-tech.com/support/

## ServiceNow use

The agent guide publishes sysObjectID 1.3.6.1.4.1.26565.4 for Model 400 and Model 410. Confirm serial and firmware OIDs on a walk before adding them to a pattern.
