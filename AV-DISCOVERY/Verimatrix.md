# Verimatrix

SNMP identification notes for ServiceNow Discovery. Every OID below is taken from the cited source.

## VCAS

- PEN: 21247
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: VCIServer Version `1.3.6.1.4.1.21247.2.1.7.1.1.5`; VLS version instance `1.3.6.1.4.1.21247.2.1.10.1.3.2.0`
- MAC OID: not published in the sources checked
- Other useful OIDs: VCIServer State `1.3.6.1.4.1.21247.2.1.7.1.1.4`. The full printed list is in `OID/V/Verimatrix/OIDS.csv`.
- SNMP versions: the hospitality overview lists SNMP v1, v2c, and v3. The training command example uses SNMPv2c.
- Notes: MIB files reside on the VCAS server and were not retrieved. The training command example uses community `public`. That example is not a separate factory-default statement. SNMP uses UDP port 161.
- Source: https://kupdf.net/download/vcasforiptv38_59bbd85608bbc5a109686e6d_pdf
- Source: https://wikileaks.org/sony/docs/05/docs/@Deals/Filmbank/VCAS%20for%20Hospitality%20IPTV%20-%20Overview.pdf

## ServiceNow use

Classify VCAS only after a walk shows enterprise 21247. Read the printed version objects after the server is otherwise identified. Do not invent a serial OID.
