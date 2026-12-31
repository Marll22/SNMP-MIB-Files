# LG Electronics

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources.

## Commercial signage

- PEN: 7824
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: a public forum packet dump labeled "OFF over snmp" decodes as an SNMPv2 set of `1.3.6.1.4.1.7824.300.3.1.0` with octet-string value `00`, community `lgecommer`. That decode is from the posted hex, not from an LG MIB.
- SNMP versions: LG signage manuals say SNMP 2.0 is supported
- Notes: LG installation manuals say that if SNMP is enabled, certain functions can be managed through SNMP, and that the list of controllable functions is in separately provided SNMP documentation. The webOS Signage developer site is partner-restricted. The forum community `lgecommer` is recorded as the community in that packet, not as a confirmed factory default.
- Sources: LG Digital Signage user guide and installation manual; https://iridiummobile.userecho.ru/communities/18/topics/15824-lg-commercial-smart-tv-snmp-protocol

## ServiceNow use

Do not build a classifier from the single power OID. Use it only as a documented private object after the device is otherwise identified. Prefer sysDescr until an LG MIB or sysObjectID is published.

## ProBeam projectors

- PEN: 7824
- Notes: The BU50RG/BU53RG/BU60RG manual says SNMP 2.0 is supported. The fetched manual does not print a community string.
- Source: https://20033507.fs1.hubspotusercontent-na1.net/hubfs/20033507/Product%20Documents/Projectors/LG/LG%20BU53RG%20Manual.pdf
