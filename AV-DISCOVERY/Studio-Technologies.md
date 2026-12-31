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

## SPLnet Model 100 and Model 112

- PEN: 26565
- sysObjectID: 1.3.6.1.4.1.26565.1.1. The agent guide calls this the device top-level OID. In `M100-MIB` that value is `m100Objects`.
- sysDescr pattern: not published in the sources checked
- Model OID: not defined as a separate product object in `M100-MIB`
- Serial OID: `serialNum` `1.3.6.1.4.1.26565.1.1.3.2`
- Firmware OID: `systemFirmwareVersion` `1.3.6.1.4.1.26565.1.1.3.3`
- MAC OID: not defined in `M100-MIB`
- Other useful OIDs: DSP firmware `dspFirmwareVersion` `1.3.6.1.4.1.26565.1.1.3.5`; temperature `m100Temp` `1.3.6.1.4.1.26565.1.1.5.1`; humidity `m100RelativeHumidity` `1.3.6.1.4.1.26565.1.1.5.3`; current LF level `splFast` `1.3.6.1.4.1.26565.1.1.1.1`; trap `splThresholdExceeded` `1.3.6.1.4.1.26565.1.0.1`. The guide says sysName factory default is "Studio Technologies, Inc." and sysLocation factory default is "Skokie, Illinois USA".
- SNMP versions: the agent guide says the Models 100 and 112 support SNMP v1 and v2c, including traps.
- Notes: The public zip `http://www.splnet.net/MIBFiles/M100-MIB.zip` contains `M100-MIB` version 3.12, released 20 January 2010. The vendor file failed `smilint -l 3` because `LAST-UPDATED` `201001200000Z` had no matching `REVISION`, and conformance group `m100UserObjectsGroup` named undefined object `userString`. The committed copy adds that revision and lists `userString1` and `userString2`, which are the objects defined in the module. After those corrections the module passed `smilint -l 3`, compiled with pysmi, and `snmptranslate` resolved `serialNum`, `systemFirmwareVersion`, `splThresholdExceeded`, and `userString1`. The companion `STI-CAPABILITIES` module failed `smilint` because it names obsolete groups and truncates `m100FreqDataGroup`, so it was not committed. The guide says sysORID is `1.3.6.1.4.1.26565.100.1`. A default community string was not published. SPLnet product sales ended on 4 September 2018.
- Source: http://www.splnet.net/SupportInfo.htm
- Source: http://splnet.net/PDFFiles/SPLnetSNMPAgentGuide_16.pdf
- Source: http://www.splnet.net/MIBFiles/M100-MIB.zip

## ServiceNow use

The Model 400-series guide publishes sysObjectID 1.3.6.1.4.1.26565.4. The SPLnet guide publishes 1.3.6.1.4.1.26565.1.1. Confirm serial and firmware OIDs on a walk before adding them to a pattern.
