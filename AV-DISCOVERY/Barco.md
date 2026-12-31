# Barco

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## ClickShare Base Unit

- PEN: 7312
- sysObjectID: LibreNMS ClickShare test data records sysObjectID `1.3.6.1.4.1.7312.2468`
- sysDescr pattern: LibreNMS ClickShare test data records sysDescr `Barco ClickShare`
- Model OID: 1.3.6.1.4.1.7312.2468.1.1.4 (article code)
- Serial OID: 1.3.6.1.4.1.7312.2468.1.1.5
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: Room name 1.3.6.1.4.1.7312.2468.1.1.1; uptime .1.1.6; total uptime .1.1.7; temperature .1.2.3; high-temperature threshold .1.2.4. sysName is hardcoded as BaseUnit.
- SNMP versions: SNMPv3
- Notes: Barco documents default SNMPv3 username Integrator and password Integrator. SNMP is enabled by default in all security levels on the listed ClickShare models. Official MIB zip R3306289 is published, SHA256 4dbb6a8fb785834413e8c255e5c776d735f6b8c7a3a896931b7c58f4bc2d3966. Direct download from this environment returned HTTP 403; the repository already contains BARCO-CLICKSHARE-MIB.
- Source: https://www.barco.com/en/support/knowledge-base/3690-clickshare-base-snmp-v-3
- Source: https://github.com/librenms/librenms/commit/3a0c164a5de86566e6a87f2c214b40c5e26a84b0

## Digital cinema projector

- PEN: 12612
- sysObjectID: not published in the sources checked
- sysDescr pattern: the cinema-nmap script reads product name from sysDescr 1.3.6.1.2.1.1.1.0 and accepts names matching DP2K/DP4K, DP100, DP90, DP1200, DP1500, DP2000, or DP3000
- Model OID: sysDescr is the model source in that script
- Serial OID: 1.3.6.1.4.1.12612.220.11.2.2.1.0
- Firmware OID: 1.3.6.1.4.1.12612.220.11.2.2.8.0 barcoPackageVersion
- MAC OID: not published in the sources checked
- Other useful OIDs: TI package 1.3.6.1.4.1.12612.220.11.1.2.12.0; TI serial .1.2.16.0; lamp serial .2.2.4.1.0; lamp article .2.2.4.2.0.
- SNMP versions: the DP projector white paper says the agent supports v1, v2, and v2c, and that the v2c public context allows access to the supported MIBs.
- Notes: The white paper says SNMP is enabled by inserting an SNMP key, and that a DP projector MIB set contains BARCO-ME-DC-REG, BARCO-ME-DC-COM, BARCO-ME-DC-TI-MON-MIB, BARCO-ME-DC-PROJ-MON-MIB, and a family MIB. No public copy of those MIB files was retrieved. Series 4 SP2K/SP4K identification in the same nmap project uses HTTP REST, not SNMP. smart-story.ru lists a Barco SNMP MIB package v2.7.0.0, but that host failed TLS from this environment.
- Source: https://github.com/jamiegau/cinema-nmap-scripts/blob/main/cinema-barco-projector.nse
- Source: https://smart-story.ru/files/products/multimedia/Projectors/Barco/DCP_Series_2/DP2K-15C/Docs/Simple%20Network%20Management%20Protocol%20DP%20projectors%20-%20English%20TDE4131_00_WhitePaper.pdf

## iQ PRO G500 and R500 Windows SNMP

- Notes: The iQ PRO G500 and R500 manuals say SNMP uses the Microsoft SNMP service and `IQProSNMP.dll`. The default community is `public` and is read-only. The iQ PRO page names MIB commands `PROJECTORTYPE` and `SERIALNUMBER`. Numeric OIDs were not printed. Do not use the ClickShare sysObjectID for these projectors.
- Source: https://www.manualslib.com/manual/452188/Barco-Iq-Pro-G500.html?page=177
- Source: https://www.manualsdir.com/manuals/52256/barco-r500.html?page=185

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.

## G60

- PEN: 12612
- Notes: The official G60 user guide network-control section lists Crestron, Extron, PJLink, AMX Device Discovery, Telnet, and HTTP. The fetched section does not mention SNMP. Do not use the ClickShare sysObjectID or the cinema DP public-context statement for G60.
- Source: https://www.barco.com/manuals/R5910888/f0kx8dfvpl17.html
