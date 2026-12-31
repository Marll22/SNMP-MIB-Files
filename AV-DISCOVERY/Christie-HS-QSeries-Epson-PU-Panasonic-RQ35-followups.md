# Christie HS Series read community private, Q Series community field, Epson PU SNMPv1, and Panasonic RQ35K recheck

SNMP identification notes for ServiceNow Discovery. Pull request #14 head `2cf53b37` was current before this commit. That branch changes Christie MIB files. This commit does not change Christie MIB files, Epson MIB files, Panasonic MIB files, or `OID/README.md`.

## Christie HS Series D13HD-HS and D13WU-HS

- PEN: 25766.
- User manual 020-000883-03 says SNMP Read Community default setting is `private`. Network factory reset restores that community to `private`, trap IP and SMTP IP to `0.0.0.0`, and LAN IP to `192.168.0.100`.
- The official Christie URL tried for this manual returned HTTP 404. The fetched copy is the same manual number from a manual archive.
- Source: https://www.manuallib.com/download/2023-10-31/HS%20Series%20D13HD-HS%20D13WU-HS%20User%20Manual.pdf

## Christie HS Series 2K

- The official HS Series 2K user manual 020-002040-01 describes SNMP Read Community as a plain-text password entered in the MIB browser. The fetched manual text does not print a default community value. Do not copy the D13HD-HS `private` default onto HS Series 2K unless that manual prints it.
- Source: https://www.christiedigital.com/globalassets/resources/public/020-002040-01-christie-lit-man-usr-hs-series.pdf

## Christie Q Series DWU1052 and DHD1052

- The Q Series network user manual says the SNMP community name can be up to 64 alphanumeric characters, and Port Settings can download a MIB file. The fetched manual text does not print a factory community name. The DHD800 `public` default is not applied to this Q Series guide.
- Source: https://www.christiedigital.com/globalassets/resources/public/020-000855-01-christie-lit-man-usr-dwu-dhd-1052-net.pdf

## Epson EB-PU1008 and related PU models

- PEN: 1248.
- The EB-PU2010/PU1008 user guide says the projector supports SNMPv1. Community name can be up to 32 alphanumeric characters. SNMP cannot be used in Quick connection mode. Up to two trap IP addresses can be set. The fetched guide does not print a factory community name.
- Source: https://download.epson.com.sg/manuals/Epson%20EB-PU2010B_PU1008B_PU1007W_PU1006W%20User%20Guide.pdf

## Panasonic PT-RQ35K

- PEN: 258.
- The PT-RQ35K operating instructions list factory network defaults DHCP Off and IP `192.168.0.8`, plus PJLink class 1 and class 2. The fetched manual text does not mention SNMP.
- Source: https://eu.connect.panasonic.com/sites/default/files/media/document/2025-01/rq35k_manual_en.pdf
