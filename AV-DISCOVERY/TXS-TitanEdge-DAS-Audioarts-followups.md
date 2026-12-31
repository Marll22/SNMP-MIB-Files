# TXS 3800, TITAN Edge, DAS Audio, Audioarts, and NETIA notes

SNMP identification notes for ServiceNow Discovery. Pull request #14 head `37732e4f` was current before this commit. That branch updates Wheatstone MIB and OID files. This commit does not change those files or `OID/README.md`.

## Sencore TXS 3800

- PEN: 9986. IANA lists Sencore.
- Notes: The TXS 3800 user manual revision 1.0 says configuration uses the web GUI or APIs including REST and SNMP. Admin menu items include SNMP Community, for manual entry of the read and write communities, and SNMP Trap Manager, for the trap destination IP address. The fetched manual text does not print factory community names, a MIB filename, or numeric OIDs. Appendix D lists Net-SNMP 5.7.1. The quick start guide prints factory management address `10.0.20.101` on eth0. The manual prints web login username `admin`. That web login is not an SNMP community. Impulse and MRD manuals that print communities `public` and `private` are separate products.
- Source: https://www.sencore.com/wp-content/uploads/2021/08/TXS-3800-Manual-8226.pdf
- Source: https://www.sencore.com/wp-content/uploads/2021/07/TXS-3800-Quick-Start-Guide-v1.0-Form-8219.pdf

## Ateme TITAN Edge

- PEN: 27338.
- Other useful OIDs: the stored `ATEME-TITAN-EDGE-MIB` places `titanEdge` at `1.3.6.1.4.1.27338.50`. The stored module is indexed in `OID/A/Ateme/OIDS.csv`. A search of the stored module for a serial scalar did not find one. Firmware appears in notification names, not as a published identity scalar in that search.
- SNMP versions: the TITAN Edge Gateway datasheet lists SNMP MIB v2c to a remote supervisor for alarms and traps.
- Notes: The datasheet does not print community strings, a sysObjectID, or numeric OIDs. A DataMiner forum reply says SNMPv1 and SNMPv2 devices often use `public` and `private`. That reply is general troubleshooting advice and is not recorded here as a TITAN Edge factory default. Do not use TITAN Live `productName` `1.3.6.1.4.1.27338.40.2` for TITAN Edge.
- Source: https://www.ateme.com/wp-content/uploads/2023/02/ateme-datasheet-titan-edge-gw-2025.pdf
- Source: A/Ateme/ATEME-TITAN-EDGE-MIB.mib

## DAS Audio INTEGRAL-MA

- PEN: no IANA enterprise number named DAS Audio was found. PEN 63640 is D.A.S. legal protection, a different registrant.
- Notes: The INTEGRAL-MA user manual says control, configuration, and management use ALMA software over Ethernet or the OSC protocol. OSC send port is 60080 and receive port is 60081. The fetched manual text does not mention SNMP. Do not classify a DAS Audio amplifier from DB Series PEN 62211 or Powersoft PEN 55933.
- Source: https://www.dasaudio.com/wp-admin/admin-ajax.php?action=force_download_descarga&file=https%3A%2F%2Fd7rh5s3nxmpy4.cloudfront.net%2FCMP829%2Ffiles%2F1%2FUM_INT_MA_EN.pdf

## Audioarts Engineering

- PEN: 41260 is Wheatstone Corporation. Wheatstone pages say Audioarts Engineering is a Wheatstone product line.
- Notes: The Wheatstone Blade page says Blades include an SNMP agent and MIB files. The BLADE-4 manual says SNMP can monitor last boot time, internal temperature, and network traffic. Those Wheatstone notes are already in the identification catalog. Pull request #14 stores the Wheatstone MIB and OID index, so this branch does not add those files. No separate Audioarts MIB or enterprise number was found.
- Source: https://wheatstone.com/product/i-o-blades/
- Source: https://bgs.cc/content/WHE-BLADE4%20Manual.pdf

## NETIA radio automation

- PEN: IANA lists 4431 as Netia and 9561 as Netia Telekom S.A. Those registrants are not confirmed as the French radio automation vendor NETIA Software.
- Notes: The NETIA Software home page lists AirDDO, AirPlaylist, AirCart, and Air Monitor. The AirDDO9 page describes AoIP, EMBER+, DHD ECP, and IP GPIO. The checked pages do not mention SNMP or publish a MIB. Do not use NETIO products PEN 47952 for NETIA Software.
- Source: https://netia.com/en/home-english/
- Source: https://netia.com/airddo9-en-full-ip/

## ServiceNow use

Do not add a TXS 3800 or TITAN Edge SNMP System OID row until a walk publishes a sysObjectID. Do not treat DAS Audio, Audioarts, or NETIA Software as SNMP classifiers from the sources checked in this pass.
