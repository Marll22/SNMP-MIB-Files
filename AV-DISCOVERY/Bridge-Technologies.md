# Bridge Technologies

SNMP identification notes for ServiceNow Discovery. Every OID below is taken from the cited source or from the MIB files.

## VB220, VB330, VB20, and VBC

- PEN: 24562, Bridge Technologies Co AS
- sysObjectID: Observium discovery recorded `.1.3.6.1.4.1.24562.10` for a device whose sysDescr was `Bridgetech probe`. The vendor alarm MIB describes `modelId` at that same OID as the model name and says it is referred to from sysObjectID.
- sysDescr pattern: Observium recorded `Bridgetech probe`. The vendor sample walk recorded `Bridgetech GIG probe, 2.6 kernel`.
- Model OID: `modelId` `1.3.6.1.4.1.24562.10`. The vendor sample walk returned `Bridgetech VB330`.
- Serial OID: not defined in the alarm or probe MIBs checked
- Firmware OID: not defined in the alarm or probe MIBs checked
- MAC OID: trap event tables in the product documentation carry agent MAC fields; a dedicated chassis MAC scalar was not identified in the committed modules
- Other useful OIDs: `deviceStatusCode` `1.3.6.1.4.1.24562.1`; `deviceStatusText` `.2`; `deviceSeverityCode` `.3`; `cpuTemperature` `.60`; channel name column `1.3.6.1.4.1.24562.510.1.2`; MLR 1-minute column `1.3.6.1.4.1.24562.520.1.7`. Full index is `OID/B/Btech/OIDS.csv`.
- SNMP versions: the vendor SNMP FAQ says SNMP v1, with RowStatus used for `trapDestinationTable`.
- Default community: the FAQ says VBC uses `private`. Probe communities are configurable.
- Notes: The repository already stored `BtechBase-MIB`, `BtechTypes-MIB`, and `BtechProbe1-MIB`. The public Observium list attachment `btech-mib-v5-0.zip` contains those modules plus `BtechAlarm-MIB`. The committed alarm copy is `B/Btech/BTECHALARM-MIB.mib`. With the companion modules on the search path, `smilint -l 3` reported only the existing `Uint32` range warning in `BtechTypes-MIB`. `mibdump` compiled `BtechAlarm-MIB`, and `snmptranslate` resolved `deviceStatusCode` to `1.3.6.1.4.1.24562.1` and `modelId` to `1.3.6.1.4.1.24562.10`. The repository probe MIB, which carries an Observium comment, names OID `.10` `probeHardware`. Discovery should treat `.10` as the model string and not assume only one descriptor.
- Source: https://lists.observium.org/hyperkitty/list/observium@lists.observium.org/message/TXEC4JWAJRBJ6EF5HQQRSV7FMJP7725D/attachment/2/btech-mib-v5-0.zip
- Source: https://lists.observium.org/hyperkitty/list/observium@lists.observium.org/thread/TXEC4JWAJRBJ6EF5HQQRSV7FMJP7725D/
- Source: vendor files `snmp-faq.txt` and `snmp-result-probe.txt` inside `btech-mib-v5-0.zip`

## VB330 user manual

- Notes: The VB330 10G Probe User Manual for software release v5.6 says the SNMP community string can be changed, and that trap destinations 1 to 3 receive SNMP traps. Setting a destination to `0.0.0.0` disables SNMP trap transmission. Setup Security Ports says Enable SNMP defaults to on. If SNMP is disabled, no MIB is available on port 161, and SNMP traps are still sent on port 162. The fetched manual text does not print a factory community name. DataMiner connector defaults of get `public` and set `private` are connector defaults.
- Source: https://www.profiber.eu/files/produkty/monitorovacie_systemy/dohlad_digitalnej_televize/1RU_sondy/VB330/Manual/vb330-5.6.0-4.pdf
- Source: https://docs.dataminer.services/connector/doc/Bridge_Technologies_VB_Probe_Series_Technical.html

## VB120 and VB120D user manuals

- Notes: The VB1-series Probe User's Manual for software release v5.6 says the SNMP community string can be changed, trap destinations 1 to 3 receive traps, and `0.0.0.0` disables trap transmission. Enable SNMP defaults to on. If SNMP is disabled, no MIB is available on port 161, and traps still leave on port 162. The fetched v5.6 text does not print a factory community name. The VB120 software 7.0 manual repeats those SNMP notes and says setting all three destinations to `0.0.0.0` also disables storing of traps accessible through SNMP queries. The v7.0 default web login is `admin` / `elvis`. That login is not an SNMP community.
- Source: https://www.profiber.eu/files/produkty/monitorovacie_systemy/dohlad_digitalnej_televize/1RU_sondy/VB120/Manual/vb120-5.6.0-4.pdf
- Source: https://www.sencore.com/wp-content/uploads/2026/09/VB120D-Manual-v7.0.0.pdf

## ServiceNow use

Add a Discovery Definition SNMP System OID row for `.1.3.6.1.4.1.24562.10` only after confirming the target returns that sysObjectID. Read `modelId` / `probeHardware` as the model string. Use sysDescr pattern `Bridgetech` when sysObjectID is absent.
