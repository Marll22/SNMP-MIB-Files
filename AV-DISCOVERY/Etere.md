# Etere

SNMP identification notes for ServiceNow Discovery. Every OID below is taken from the cited source.

## Etere automation and MAM

- PEN: 12667, ETERE
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: the user guide prints `ETERE-MIB` with trap payload objects under `1.3.6.1.4.1.12667.2`: `Company` `.1`, `AgentDescription` `.2`, `Uid` `.3`, `Owner` `.4`, `Description` `.5`, `Cod_error` `.6`, `Severity` `.7`, `EtereUser` `.8`, `LoginName` `.9`, `SendTime` `.10`, `PcName` `.11`, `Installation` `.12`, `Reserved` `.13`. Severity values are printed as 0=info, 1=warning, 2=error.
- SNMP versions: the guide says Etere modules send and receive SNMP trap messages. It does not name v1, v2c, or v3.
- Notes: The printed MIB uses identifiers that start with an uppercase letter and `Cod_error` contains an underscore. The reconstructed text failed `smilint -l 3`, so the MIB file was not committed. The printed OIDs are indexed as web-documented rows in `OID/E/Etere/OIDS.csv`.
- Source: https://guide.etere.com/Chapter/Index?chapternumber=59.8.3.13
- Source: https://guide.etere.com/Chapter/Index?chapternumber=59.8.3.1
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## ServiceNow use

Treat Etere hosts as software CIs. Use the printed trap payload OIDs only after a trap capture confirms the enterprise branch. Do not classify from a sysObjectID until a walk records one.
