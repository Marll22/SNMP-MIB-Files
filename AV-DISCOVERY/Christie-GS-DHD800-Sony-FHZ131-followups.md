# Christie GS Series read community private, DHD800 community public, Sony FHZ131L PJ Talk community, and projector rechecks

SNMP identification notes for ServiceNow Discovery. Pull request #14 head `2cf53b37` was current before this commit. That branch changes Christie MIB files. This commit does not change Christie MIB files, Barco OID files, Sony MIB files, or `OID/README.md`.

## Christie GS Series DHD700-GS, DWU700-GS, DHD850-GS, and DWU850-GS

- PEN: 25766.
- User manual 020-001044-03 says the SNMP Read Community default setting is `private`. The manual calls that value a plain-text password that must also be entered in the MIB browser. Network factory reset restores SNMP Read Community to `private`, trap IP and SMTP IP to `0.0.0.0`, and LAN IP to `192.168.0.100`.
- Do not use the LW555 or DHD800 `public` default for these GS Series models.
- Source: https://www.christiedigital.com/globalassets/resources/public/020-001044-03-christie-lit-man-usr-gs-series.pdf

## Christie DHD800

- PEN: 25766.
- The DHD800 network manual says the projector allows Refer read-only access only. Community name refer default is `public`. Trap community default is `public`.
- Source: https://www.christiedigital.com/globalassets/resources/public/020-000246-01-dhd800-network-and-operation-user-manual.pdf

## Sony VPL-FHZ131L, VPL-FHZ101L, and VPL-FHZ91L

- PEN: 122.
- The operating instructions list SNMP among the supported control protocols and say SNMP does not support IPv6. The fetched manual text does not print an SNMP community default.
- The same manual says the Advertisement and PJ Talk community factory default is `SONY`, limited to four alphanumeric characters. That string is not documented as the SNMP community. Do not copy the VPL-FHZ85 factory community `Public` onto this model from the FHZ85 help guide alone.
- Source: https://cdn.assetserver.net/_assets/sony/pdf/vplfhz131lb-manual.pdf

## Vivitek DU8090Z, Digital Projection Titan Laser, and Barco F80

- The Vivitek DU8090Z/DU8190Z remote communication manual documents web control and TCP port 7000. The fetched manual text does not mention SNMP.
- The Digital Projection Titan Laser user manual documents LAN control, Projector Controller, PJ-Link, and Art-Net. The fetched manual text does not mention SNMP. An Ateme TITAN Live encoder manual is a different product and is not used for these projectors.
- The Barco F80 user manual text fetched in this pass describes LAN settings and does not mention SNMP. The existing Barco DP white paper still records the v2c public context for cinema projectors.
- Source: https://production.vivitek-api.hws7.nl/files/download/776/Vivitek%20Remote%20control%20communication%20protocol.pdf
- Source: https://digitalprojection.co.uk/dpdownloads/User%20Guides/Titan-Laser-II/Titan%2047000%20WU_43000%20WU_42000%20WU_41000%204K-UHD_37000%204K-UHD%20UM_01_English.pdf
- Source: https://www.manualslib.com/manual/2075470/Barco-F80.html
