# Codan

SNMP identification notes for ServiceNow Discovery. The repository already stores Codan modules under `C/Codan/`.

## RBUC block upconverter

- PEN: 23304, Codan Limited
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: `deviceType` `1.3.6.1.4.1.23304.2.1.2.10` returns model and software version. `idInfo` `1.3.6.1.4.1.23304.2.1.3.1` returns firmware revision, serial number, and model in one string.
- Serial OID: no separate serial scalar. Use `idInfo`.
- Firmware OID: included in `idInfo` and `deviceType`.
- MAC OID: not published in the sources checked
- Other useful OIDs: `temperature` `1.3.6.1.4.1.23304.2.1.2.6`; `txPower` `.2.1.2.2`; `faults` `.2.1.2.4`.
- SNMP versions: sat-nms driver page says port 161. Default community named for the 7586L controller is `rbuccom`.
- Notes: Stored `RBUC-MIB` resolves with `snmptranslate` for `idInfo`, `temperature`, and `deviceType`. `smilint -l 3` reports a textual-convention error and a redefined named bit in the stored file. The stored file was left unchanged. CPI now sells the former Codan BUC line.
- Source: `C/Codan/RBUC-MIB.mib`
- Source: https://satservicegmbh.de/files/satnms/doc/MNC/manual/device-driver-descriptions-codan-buc-7586l.html

## ServiceNow use

Classify a Codan RBUC only after a walk confirms `1.3.6.1.4.1.23304.2.1`. Parse `idInfo` for serial, model, and firmware. Use `temperature` and `faults` for health.
