# RX1290, Axon RRS18, SeaChange, Davicom Cortex, and Nimbra community follow-ups

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are recorded only when a checked source published them or when a stored MIB assignment was resolved with snmptranslate. Pull request #14 head `4a940a91` was current before this commit. That branch updated Austin Hughes, Juniper, Korenix, TP-Link, UC Davis OID indexes, and `OID/README.md`. This branch did not change those files. The DM240XR notes were already on the remote branch in `98d5226b`.

## Ericsson RX1290

- PEN: not confirmed for this receiver in the pages checked. Ericsson Television rows already in this catalog use PEN 1773 for CE host cards. Do not classify an RX1290 from PEN 1773 or from Ericsson PEN 193 unless a walk shows that tree.
- Notes: The RX1290 reference guide for software 3.0.0 and later says the Ethernet port is used for SNMP control, and that the control mode must be set to `NETWORK (SNMP)` in menu 7.1. The same guide says the remote control protocols are not contained as part of the product, and that a license fee, NDA, or other agreement with Ericsson may be necessary. The specification table names the SNMP control standard `Ericsson SNMP Control MIB`. No public copy of that MIB was retrieved. The checked pages do not print a community default or a numeric OID. Grass Valley iControl lists `SNMP — Ericsson/Tandberg RX1290`.
- Source: https://snr.systems/site/data-files/site/data-files/%D0%90%D1%80%D1%85%D0%B8%D0%B2/Tandberg/Manuals/MANUAL_RX1290.pdf
- Source: https://www.manualsdir.com/manuals/795995/grass-valley-icontrol-supported-devices-v2.html?page=27

## Axon RRS18 and SDR08

- PEN: 7829. The RRS18 technical manual says enterprise 7829 is Axon Digital Design, and that two nodes are defined: `synapse` and `synapsetraps`.
- Notes: The same manual says the agent conforms to SNMPv1 and MIB-II, that MIB files are supplied on the Synapse CD-ROM, and that there is one fixed community, the standard `public` community, for both MIB-II and the Synapse MIBs. Trap destination is enabled with `Trap-Dest_0` and the address is set in `TD_0`. The default for `Trap-Dest_0` is off. Numeric card OIDs were not printed. SDR08 is an SD-SDI reclocking distribution amplifier in a Synapse frame. Grass Valley iControl monitors RRS08, RRS18, PBS03, and SDR08 with plug-in `IC-SNMP-144`. The RRS18 community statement was not applied to RRS08 unless an RRS08 source prints the same sentence. No public Axon MIB file was retrieved.
- Source: https://kipdf.com/rrs18-rack-controller-with-snmp-agent-for-the-sfr18_5aeba0c47f8b9a48268b4636.html
- Source: https://www.manualsdir.com/manuals/795995/grass-valley-icontrol-supported-devices-v2.html?page=13

## SeaChange MediaServer 1200

- PEN: 1971. IANA lists SeaChange International.
- Notes: Grass Valley iControl lists MediaServer 1200 with plug-in `SNMP — Seachange MSV 1200 Media Server`, order `IC-SNMP-203`, and SPOT with plug-in `IC-SNMP-150`. The checked iControl pages do not print a MIB filename, community, or numeric OID. A MIB browser page names `m1200` at `1.3.6.1.4.1.6296.1.12.6`. IANA lists 6296 as DASAN Co., LTD. DASAN-PRODUCTS-MIB uses that node for a DASAN m1200 platform. Do not use `1.3.6.1.4.1.6296.1.12.6` as a SeaChange MediaServer 1200 identifier. No public SeaChange MIB file was retrieved.
- Source: https://www.manualsdir.com/manuals/795995/grass-valley-icontrol-supported-devices-v2.html?page=72
- Source: https://mibs.librenms.org/mib/dasan/DASAN-PRODUCTS-MIB/
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## Davicom Cortex and MAC units

- PEN: 14665. The Davicom reference manual says SNMP trap alarms use enterprise `.1.3.6.1.4.1.14665`.
- Notes: The version 5.56 reference manual names MIB file `COMLAB-SNMP-MIB.my` and says the actual MIB is on the installation DVD. The Cortex series reference guide says the Cortex MIB downloads from the unit under System, IP Configuration, SNMP Agent. The same guide says the SNMP command port default is 161 and the trap port default is 162. Read-only, read/write, and trap communities are configurable. The checked guide pages do not print the factory community values. A Davicom knowledge-base example that sets a CyberPower power bar to `public` and `private` is about the polled power bar, not a Davicom factory default. No public Davicom MIB file was retrieved. LibreNMS does not ship a Davicom MIB folder in the directory listing checked.
- Source: https://dex.davicom.com/wp-content/uploads/2019/06/Davicom-Reference-Manual-V5.56-MAN1003-June-2016.pdf
- Source: https://dex.davicom.com/wp-content/uploads/2020/01/Cortex-Series-Reference-Guide-v1.pdf

## Net Insight Nimbra community examples

- PEN: 2928. The stored `NETI-COMMON-MIB` says product OIDs under `netiReg` are used in sysObjectID. `snmptranslate` resolved `nimbra680` to `1.3.6.1.4.1.2928.1.10`. That value was already recorded in the Net Insight notes.
- Notes: The Nimbra One Element Manager manual shows a read-only community example of `public` and a read-write community example of `private` when describing the default LCD configuration. Those pages present the values as the mapping used by the SNMP page. Confirm the live community before treating the examples as the site setting.
- Source: N/Net Insight/NETI-COMMON-MIB.mib
- Source: https://www.manualslib.com/manual/1360460/Net-Insight-Nimbra-One.html?page=66

Do not classify an RX1290 until the SNMP control mode is enabled and a walk shows a private tree. Use Axon community `public` for an RRS18 only after confirming the unit is that rack controller. Do not use the DASAN m1200 OID for a SeaChange MediaServer. Download the Davicom MIB from the unit before building a private-OID pattern.
