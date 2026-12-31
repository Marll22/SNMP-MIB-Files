# MediaPlex-20, TT4130, and TT6120 follow-ups

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are recorded only when a checked source published them or when the printed index path computes the dotted form. Pull request #14 head `4a940a91` was current before this commit. That branch does not change SkyStream or Tandberg Television files. The TT1260 notes were already on the remote branch in `1e3c7413`.

## SkyStream MediaPlex-20

- PEN: 3511. IANA lists SkyStream, Inc. The MediaPlex-20 user guide prints the MIB index path iso (1), org (3), dod (6), internet (1), private (4), enterprises (1), skyStream (3511), skyStreamMgmt (3), skyStreamMediaPlex (7), skyStreamMediaPlexMibObjects (1). Those indexes compute `skyStreamMediaPlex` `1.3.6.1.4.1.3511.3.7` and `skyStreamMediaPlexMibObjects` `1.3.6.1.4.1.3511.3.7.1`.
- Other useful OIDs: the same guide prints child indexes under `skyStreamMediaPlexMibObjects`, including software objects (5), chassis objects (22), and alarms objects (27). Those indexes compute `1.3.6.1.4.1.3511.3.7.1.5`, `.22`, and `.27`. The guide names `softwareCurrentVersionNumber` and says the chassis MIB provides chassis inventory. It does not print the numeric serial OID or a sysObjectID value.
- SNMP versions: the guide says SNMP v1, v2c, and v3 are supported.
- Notes: Read, read/write, and trap communities are configurable in the web page and the `snmp-server` CLI. A sample running configuration prints `snmpReadCommunity "public"`, `snmpReadWriteCommunity "private"`, and `snmpTrapCommunity "private"`. The guide does not label those sample values as factory defaults. The guide lists MIB files including `SKYSTREAM-ROOT-MIB.txt`, `SKYSTREAM-PRODUCTS-MIB.txt`, and the `MEDIAPLEX-*-MIB` modules. GitHub code search for `SKYSTREAM-ROOT-MIB` returned no file. The earlier note that MediaPlex could not be classified from PEN 3511 is superseded for MediaPlex-20 by this printed index path. iPlex and nCompass still have no printed enterprise path in the pages checked.
- Source: https://manualzz.com/doc/29729654/skystream-networks-mediaplex-20-user-guide
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## Tandberg Television TT4130

- PEN: not printed for this analyzer in the pages checked. Other Tandberg Television products in this catalog use PEN 1773. Do not classify a TT4130 from Cisco/Tandberg codec PEN 5596.
- Notes: The TT4130 product leaflet says the unit has an SNMP agent for alarm trap reporting to a network management system, including TANDBERG nCompass. Grass Valley iControl lists plug-in `SNMP — Ericsson TT4130`, order `IC-SNMP-122`. The checked leaflet and iControl pages do not print a community, MIB filename, or numeric OID. A Tandberg codec SNMP application note describes PEN 5596 and default community `public`. That note is for videoconference codecs, not the TT4130.
- Source: https://www.manuallib.com/download/named/6b/tandberg-tt4130-product-leaflet.pdf
- Source: https://manualzz.com/doc/65925732/grass-valley-icontrol-reference-guide

## Tandberg Television TT6120

- PEN: not printed for this processor in the pages checked. Do not classify a TT6120 from Cisco/Tandberg codec PEN 5596.
- Notes: The TT6120 brochure lists SNMP remote control and a web interface. The DataMiner TT6120 connector polls the unit over SNMP port 161. Connector defaults are get community `public` and set community `private`. Those are connector defaults. The connector General page displays model number and MIB and TCF versions. The Board Info page lists board type, serial number, and firmware versions. The connector page says the device MIB advises against accessing the device while the display is locked. No numeric OID or public TT6120 MIB was retrieved. A TT6120 release note mentions an SNMP MIB variable for QAM spectrum inversion and does not print the OID.
- Source: https://docs.dataminer.services/connector/doc/Tandberg_TT6120_Technical.html
- Source: https://www.yumpu.com/en/document/view/35282192/tandberg-tt6120-mhz-10-06pdf-mega-hertz
- Source: https://studylib.net/doc/8538311/1---hdrollout

## ServiceNow use

Classify a MediaPlex-20 from PEN 3511 together with a walk under `1.3.6.1.4.1.3511.3.7`. Read firmware from `softwareCurrentVersionNumber` only after a walk confirms that object on the target release. Do not classify a TT4130 or TT6120 from PEN 5596, and do not apply codec community `public` to those broadcast units.
