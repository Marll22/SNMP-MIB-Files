# Sharp NEC projector SNMP advisory, Dell 4320 sysObjectID, SMART UF70 and UF75 communities, and projector rechecks

SNMP identification notes for ServiceNow Discovery. Pull request #14 head `2cf53b37` was current before this commit. That branch indexes 3Com PathBuilder objects and updates `OID/README.md`. Pull request #14 also updates the Dell OID index. This commit does not change those files, Dell OID files, SMART MIB files, or `OID/README.md`.

## Sharp NEC Display Solutions projectors

- PEN: 119.
- JVN advisory JVNVU#91077448, last updated 2025-12-09, says multiple Sharp NEC Display Solutions projectors have SNMP enabled by default and can be accessed with community name `public`. The same advisory says SNMP enable or disable cannot be changed on the projector management page. CVE-2024-7011 is named.
- The Sharp Displays Japan advisory page lists affected JL models including NP-P525ULJL, NP-P605ULJL, NP-MC332WJL, NP-ME372WJL, NP-P554UJL, NP-P547ULJL, NP-P627ULJL, NP-PV730UL-BJL, NP-PV800UL-BJL, NP-PE456USLJL, and NP-PE506ULJL. That page describes a denial-of-service condition and firmware update. The fetched Japanese page does not itself print the community string.
- NVD lists additional NP models for CVE-2024-7011, including NP-P525UL, NP-P605UL, and NP-PV800UL-W. NP-PA803U is not in the NVD model list checked here. The earlier PA803U manual recheck still stands for that model.
- Source: https://jvn.jp/en/vu/JVNVU91077448/index.html
- Source: https://sharp-displays.jp.sharp/jp/support/info/Projector_vulnerability_202408.html
- Source: https://nvd.nist.gov/vuln/detail/cve-2024-7011

## Dell 4320

- PEN: 674.
- The Dell 4320 SNMP command-set document lists sysDescr `Dell 4320`, sysObjectID `1.3.6.1.4.1.674.10901.200.11`, and pdmGeneralProductName `Dell 4320`. Serial is described as the last seven characters of the PPID.
- The existing 4220/4320 identification row cites the 4220 command set and sysObjectID `1.3.6.1.4.1.674.10901.200.10`. Classify a 4320 with the 4320 table value, and confirm with pdmGeneralProductName.
- The 4220/4320 user guide says the web page sets the SNMP write community and that the projector must be restarted after the change. UDP/TCP 161 is listed for SNMP. The fetched user guide does not print a factory community name.
- Source: https://downloads.dell.com/manuals/all-products/esuprt_display_projector/esuprt_projector/dell-4320_reference%20guide2_en-us.pdf
- Source: https://dl.dell.com/manuals/common/dell-4220_user%27s%20guide_en-us.pdf

## SMART Board 480i6 and 800i5

- PEN: 29485.
- The official SMART Board 480i6 guide says the system uses the UF70 projector. Read-only community default is `public`. Read/write community default is `private`. The SNMP agent can be turned on or off. The agent supports SNMP version 1 or 2. Network features stay off until Network and VGA Out is enabled or the RS-232 command `vgaoutnetenable=on` is sent.
- The official SMART Board 800i5 guide says the system uses the UF75 or UF75w projector and prints the same community defaults, `public` and `private`.
- Existing UF70 and UF75 rows already record the public MIB product nodes. These community defaults were not previously copied onto those rows.
- Source: https://downloads.smarttech.com/media/sitecore/en/support/product/smartboards-fpd/480i6series/guides/usersguidesb480i6v19sept13.pdf
- Source: https://downloads.smarttech.com/media/sitecore/en/support/product/smartboards-fpd/800i5series/guides/guidesb800i5and800i5smpconfiganduserv18jan12.pdf

## Eiki, Sanyo, Samsung, LG, and Sharp PG-F325W

- The Eiki LC-XL100A/XL200A network manual says Refer community default is `public` and trap community default is `public`. Access is read-only. Up to 10 trap addresses can be registered.
- The Sanyo PLC-XU106 network manual prints the same `public` defaults and says the private MIB is `Mibinfo/XUPjNet.mib` on the CD-ROM. That CD file was not retrieved in this pass. The existing Sanyo row already records the public refer community.
- The Samsung SP-M255 owner manual describes web management and Samsung Projector Manager. The fetched manual text does not mention SNMP. A Samsung camera manual community is not a projector default.
- The LG ProBeam BU50RG/BU53RG/BU60RG manual says SNMP 2.0 is supported. The fetched manual does not print a community string. The fetched NaViSet Administrator 2 quick start guide does not mention SNMP.
- The Sharp PG-F325W setup manual lists factory IP `192.168.150.2`. The fetched setup manual text does not mention SNMP.
- Source: https://www.audiogeneral.com/eiki/lcxl200a_network.pdf
- Source: https://www.audiogeneral.com/Sanyo/plcxu106_network.pdf
- Source: https://www.purelandsupply.com/Images/OwnersManuals/Samsung/SAMSUNG%20SP-M255.pdf
- Source: https://20033507.fs1.hubspotusercontent-na1.net/hubfs/20033507/Product%20Documents/Projectors/LG/LG%20BU53RG%20Manual.pdf
- Source: https://sharpone.sharp.co.uk/api/pim/download/b56d9f29-c70f-4d4a-b8f4-3b98c3c9bdbe
