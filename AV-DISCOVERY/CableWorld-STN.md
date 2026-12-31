# CableWorld and STN

SNMP identification notes for ServiceNow Discovery. Every OID below is taken from the cited source.

## CableWorld receivers, remultiplexers, and IP ChangeOver

- PEN: 29143, CableWorld Ltd.
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not defined in the published trap MIB
- Serial OID: not defined in the published trap MIB
- Firmware OID: not defined in the published trap MIB
- MAC OID: not defined in the published trap MIB
- Other useful OIDs: trap text `rndErrorDesc` `1.3.6.1.4.1.29143.2.1.1`; severity `rndErrorSeverity` `1.3.6.1.4.1.29143.2.1.2`; tuner number `tunernumber` `1.3.6.1.4.1.29143.2.1.3`; GEC2 temperature trap `trGECIITemperatureError` `1.3.6.1.4.1.29143.2.2`. Full index is `OID/C/CableWorld/OIDS.csv`.
- SNMP versions: the firmware page describes the file as a MIB for SNMP-based monitoring systems and lists trap messages. It does not state v1, v2c, or v3.
- Notes: The public firmware page publishes `cableworld mib file version 0-3.zip`, dated 26 February 2018. The extracted module is `CableWorld-MIB`. `smilint -l 3` reported an illegal identifier `trLowC/N`, an invalid `LAST-UPDATED` value, a missing revision, an invalid `Octetstring` import, and non-ASCII description characters. The module was not committed. Numeric assignments from that file were indexed as web-documented rows.
- Source: https://cableworld.hu/en/downloads/firmware-eng-down

## CW-4268 QAM Modulator-8

- PEN: 29578, STN BV. The CW-4268 manual says the modulator is a common product with STN B.V.
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: `devType` `1.3.6.1.4.1.29578.1.1.4.1`. The MIB example type string is `DQ800AC`.
- Serial OID: `devSerialNumber` `1.3.6.1.4.1.29578.1.1.4.2`
- Firmware OID: `devFirmwareVersion` `1.3.6.1.4.1.29578.1.1.4.3`
- MAC OID: not published in the sources checked
- Other useful OIDs: temperature `tmpTemperature` `1.3.6.1.4.1.29578.1.1.2.1`; measured RF level `rfLevelMeasured` `1.3.6.1.4.1.29578.1.1.1.2`. Full index is `OID/S/STN BV/OIDS.csv`.
- SNMP versions: the SW-4268 manual says parameters can be queried and set with SNMP and a MIB browser. It does not state v1, v2c, or v3.
- Notes: The manual gives factory IP `10.123.13.103` and says `DQAMMIB.MIB` is installed in `SW_4268\Tools`. The public installer `setup_sw_4268v105.exe` is a Clickteam package. Decompressing its bzip2 streams yielded `DQAM-MIB` version 16.0 and an older version 12.0 copy. Version 16.0 failed `smilint -l 3` because `MODULE-IDENTITY` is not the first declaration, several `Integer32` objects carry enumerations, and trap `trTemperatureError` references undefined object `DevTemp`. The module was not committed. Assignments from version 16.0 were indexed as web-documented rows.
- Source: https://cableworld.hu/en/downloads/software-eng-down
- Source: https://cableworld.hu/downloads/user_manuals/4268help_a.pdf

## ServiceNow use

Classify CableWorld trap senders with PEN 29143 only after a walk confirms the enterprise objects. Classify CW-4268 with `devType` and collect serial and firmware from the STN objects after a walk confirms those instances exist.
