# AV SNMP discovery data

This folder collects SNMP facts that help build ServiceNow Discovery classifiers and patterns for audio/visual devices. It is a source catalog, not a tested Discovery update set.

## Files

- `AV-SNMP-IDENTIFICATION.csv` is the master table. Columns are manufacturer, PEN, model/product family, sysObjectID, sysDescr pattern, model OID, serial OID, firmware OID, MAC OID, other useful OIDs, SNMP versions, default community/notes, and source URL.
- One markdown file per manufacturer summarizes the same facts and how to use them. Current files include AJA, AMX/Harman SVSI, Ashly, astrastudio, Ateme, Atlona, Audinate, Avocent, Barco, Biamp, Blackmagic Design, Bose, BrightSign, Calrec, Canon projectors, Christie, Cisco/Tandberg, Clear-Com, ClearOne, Crestron, Crown, d&b audiotechnik, Datasat, DB Series, Dell projectors, Digital Projection, Dolby, Doremi Labs, Epson, Evertz, Exterity/VITEC, Extron, GDC Technology, Grass Valley, Green Hippo, Haivision, Harris/Imagine Selenio, Hitachi, JVC, Kiloview, Kramer, L-Acoustics, Lab.gruppen, Lawo, LG Electronics, Lightware, MA Lighting, Meyer Sound/Avolites, NEC/Sharp NEC, NovaStar, Optoma/BenQ/Vivitek, Panasonic, Peak Audio CobraNet, Planar, Poly, Powersoft, Printer Working Group, QSC/Q-SYS, Qube Cinema, Riedel, Ross Video, Samsung, Sanyo/Eiki, Sennheiser, Shure, Sony, SpinetiX, Studer, USL, Raritan, Adder, ATEN, IHSE, Guntermann & Drunck, Matrox, Datapath, Symetrix/Yamaha/ETC, Magewell/Teradek/Brompton/Colorlight, ViewSonic/InFocus, Vizrt, Yealink, ZeeVee, i-PRO, Casio, Fujifilm, Ricoh projectors, Maxell, Absen/Unilumin, Logitech, LifeSize, Marshall/Lumens/PTZOptics/Vaddio, Daktronics, Black Box, Projectiondesign, AtlasIED, Tektronix, Appear/Nevion, TOA/Wohler/SSL, RTS/Telex, FOR-A, Wheatstone, Studio Technologies, Telos/Axia, Bogen, Lutron/Pathway/Pharos, wireless/broadcast follow-ups, Analog Way, Lynx Technik, Ensemble Designs, Middle Atlantic, Luxul, SurgeX, Netgear AV, switching/power/control follow-ups, Nautel, Broadcast Tools, Telestream, DirectOut, control/cinema/broadcast follow-ups, Inovonics, Barix, Luminex, broadcast audio/lighting follow-ups, SMART Technologies, Thinklogical, Promethean, Ampetronic, WolfVision/Mersive, Bosch Praesideo, beyerdynamic/Listen/Williams AV, Electro-Voice/Dynacord, JBL DSi, Rane, amplifier follow-ups, Itelco, Artel, Elenos/Broadcast Electronics, Avid, EVS, Videotek, video-processor/broadcast follow-ups, Panduit, Omneon, display/broadcast/power follow-ups, EIZO, Hisense, Alcorn McBride, Philips PPDS, iiyama, Mayah, Rose Electronics, AG Neovo, Elo Touch, Hanwha Vision, Axis, Bosch Security, VIVOTEK, MOBOTIX, Avigilon, Pelco, Hikvision, Dahua, Uniview, camera follow-ups, audio/show-control/display follow-ups, IRT Electronics, Leader Electronics, Pro-Bel/Snell Vega, Grandstream, Pakedge/Araknis, Leitch/Harris X50, Axon Digital Design, Pexip/StarLeaf/ChyronHego, Robe/Clay Paky/Elation, Antrica, APC rack PDUs, and NanoLumens/Four Winds/Belkin/Clockaudio/Hitachi Kokusai, rack PDU follow-ups, AudioScience/AETA/Qualis, Dantel/KV2/LDA/Phantomtronics, Tandberg Television, Elber, Videoframe Systems, IANA broadcast follow-ups, PCS Electronics, Ecreso, codec/transmitter follow-ups, Arkona Technologies, Crystal Vision, Sonifex, TRedess, Etere, Icareus, Junger Audio, Linear Acoustic, Broadcast Devices/DK-Technologies/Egatel/Mier, 2wcom/Deva/DaySequerra/RTW follow-ups, ProTelevision, remaining AV follow-ups, CableWorld/STN, PBI, Bridge Technologies, Sencore, Vermax/Qligent/Techex/TAG/Digital Alert Systems, 2N, Commend, intercom/camera/encoder follow-ups, Network Technologies ENVIROMUX, TSL Products, Net Insight, Gude, Phabrix, Eurotek, Tripleplay, DekTec, SVP Broadcast Microwave, media-server/broadcast follow-ups, Studio Network Solutions, camera/LED/storage follow-ups, microwave/prompter follow-ups, test/transmitter/AoIP follow-ups, Newtec, Comtech EF Data, WORK Microwave, Teleste, WISI, Sumavision, Blankom, Envivio, Elemental Technologies, Televes, Casa Systems, Scientific Atlanta, MediaHawk, Triax, Promax, Cisco DCM, Harmonic ProStream, Volicon, MediaKind AVP, Synamedia, VideoServer, Nielsen Media Research, Japan Radio Co., Technicolor COM3000, IRT transmitter control, TASCAM Sonicview, SNR IPQAM, Kylone, ATX Networks, Afar Communications, Infinet, and encoder/headend follow-ups.

## How to use this in ServiceNow

1. SNMP classify probe. Discovery reads `sysObjectID` (`1.3.6.1.2.1.1.2.0`) and looks it up in Discovery Definition > SNMP System OIDs (`discovery_snmp_oid`). Add a row only for a sysObjectID that a source actually recorded. Several AV devices, including some Crestron, Christie, and Exterity units, have been observed with the generic net-snmp sysObjectID `1.3.6.1.4.1.8072.3.2.10`. Those need a second classifier on `sysDescr` or a private model OID.
2. Identification pattern. After classification, query the model, serial, and firmware OIDs in the CSV. Also query standard ENTITY-MIB columns when the device populates them: `entPhysicalSerialNum` `1.3.6.1.2.1.47.1.1.1.1.11`, `entPhysicalModelName` `1.3.6.1.2.1.47.1.1.1.1.13`, `entPhysicalMfgName` `1.3.6.1.2.1.47.1.1.1.1.12`. ServiceNow documents that network-device model and manufacturer come from the SNMP System OID row when sysObjectID matches, and from ENTITY-MIB when it does not. See https://support.servicenow.com/kb?id=kb_article_view&sysparm_article=KB0687582.
3. CMDB class. Map projectors and displays to a display or projector class, conferencing codecs to a conferencing class, DSPs and amplifiers to an AV hardware class, and ClickShare or similar gateways to the class your CMDB already uses for collaboration endpoints. This catalog does not create those classes.
4. Credentials. Use the SNMP version and community notes in the manufacturer file. Where a vendor says SNMP is disabled by default, Discovery will not classify the device until SNMP is enabled.

## Rules used here

- A blank cell means the checked source did not publish that value.
- sysDescr patterns are recorded only when a source showed the string or a detection regex.
- Inferred statements are labeled in the manufacturer notes.
- Biamp Devio and Harman/AMX SVSI MIB files are tracked in pull request #14 and are referenced here without copying those files.

## Standard OIDs worth probing on every AV device

| OID | Object | Use |
| --- | --- | --- |
| 1.3.6.1.2.1.1.1.0 | sysDescr | Fallback classifier |
| 1.3.6.1.2.1.1.2.0 | sysObjectID | Primary classifier |
| 1.3.6.1.2.1.1.3.0 | sysUpTime | Reachability and uptime |
| 1.3.6.1.2.1.1.5.0 | sysName | CI name, except ClickShare where sysName is the fixed string BaseUnit |
| 1.3.6.1.2.1.2.2.1.6 | ifPhysAddress | MAC, when the device implements IF-MIB |
| 1.3.6.1.2.1.47.1.1.1.1.11 | entPhysicalSerialNum | Serial, when ENTITY-MIB is populated |

These standard objects are useful only when a walk shows the device implements them. This catalog does not claim that every listed manufacturer populates ENTITY-MIB.
