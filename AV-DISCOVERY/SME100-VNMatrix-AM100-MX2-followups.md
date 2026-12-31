# Extron SME 100 and VN-Matrix communities, Crestron AM-100 and 4-Series SNMP setup, Atlona Velocity traps, and Lightware MX2 ports

SNMP identification notes for ServiceNow Discovery. Pull request #14 head `e28abec0` was current before this commit. This commit does not change PR #14 files, ZeeVee MIB files, Crestron MIB files, or `OID/README.md`.

## Extron SME 100

- PEN: 18026.
- The SME 100 user guide page 93 says that by default the SME 100 uses `public` as its community name. Supported SNMP data objects are read-only MIB-II, RFC 1213. The guide lists SNMP v1 and SNMP v2c.
- Page 155 prints SIS defaults: community public default `public`, community private default `private`. The same page says SNMP access can be enabled or disabled. Contact and location default to `Not Specified`.
- Source: https://www.manualsdir.com/manuals/312203/extron-electronics-sme-100-user-guide.html?page=93
- Source: https://www.manualsdir.com/manuals/312203/extron-electronics-sme-100-user-guide.html?page=155

## Extron VN-Matrix 200 and VN-Matrix 300

- PEN: 18026.
- The VN-Matrix 200 series manual page 96 says SNMP communication complies with SNMPv3, and traps comply with SNMPv1 and SNMPv2c. The SNMP password is the administrator password, default `admin`. SNMPv3 requires an eight-character password, so `admin` is padded to `adminadm`. The community string defaults to `public`.
- The VN-Matrix 300 user guide page 71 prints the same password, padding, trap-version, and community `public` defaults.
- A numeric sysObjectID was not printed on those pages.
- Source: https://www.manualsdir.com/manuals/312462/extron-electronics-vn-matrix-200-series-vnc-200-dvi-vne-200-dvi-vnd-200-dvi.html?page=96
- Source: https://www.manualsdir.com/manuals/312236/extron-electronics-vn-matrix-300-user-guide.html?page=71

## Crestron AM-100 and 4-Series

- PEN: 3212.
- The AM-100 operations guide says the default SNMP settings are version 2c, Public Community `public`, and Private Community `private`. The guide also lists SNMP versions 1, 2c, and 3.
- The 4-Series security reference guide Doc. 9063F says the device supports SNMP v2x and v3. SNMP is enabled with `snmp enable`. A manager must be added with `snmpmanager` and a community name. For SNMPv2, that community name is the community string. `snmpallowall` defaults to off, so a community-only request must come from the manager IP address defined with `snmpmanager`.
- The fetched 4-Series guide text does not print a factory community named `public`. Do not copy the AM-100 `public` and `private` defaults onto a 4-Series processor.
- Source: https://www.crestron.com/getmedia/a3eb4d0e-f317-4a42-bdbc-a94b9226b0ed/mg_og_am-100_1
- Source: https://www.crestron.com/getmedia/092281be-65d9-40e8-983b-926a174c007a/mg_sr_4-series-control-systems

## Atlona AT-OME-SW32 and Velocity Device Manager

- The AT-OME-SW32 manual prints static IP mode address `192.168.1.254` and web login `admin` / `Atlona`. The fetched manual text does not mention SNMP. Those values are network and web defaults, not SNMP communities.
- The Velocity Device Manager manual says SNMP notifications use an IP address, an IP port, and a community string defined by the watch device. That community is a manager setting, not an Atlona device factory default.
- Source: https://images.salsify.com/image/upload/s--Lhr7GVTY--/35db0d3543e719d45f4b80c221c73586b16c4599.pdf
- Source: https://ts.atlona.com/pdf/manuals/AT-VDM-SW.pdf

## Lightware MX2-HDMI20

- The MX2-HDMI20 security application note revision v1.1 dated 04-03-2025 lists remaining ports when the firewall is enabled: SSH 22, HTTP 80, ping, LDAP/LDAPS, and Avahi 5353. The note says the firewall closes LW3 port 6107 and LW2 port 10001. The fetched note does not mention SNMP or UDP 161.
- The local LW3 user is `lw3user` with default password `lw3password`. That login is not an SNMP community.
- Lightware Open API documentation lists default ports LW2 TCP 10001, LW3 TCP 6107, and REST HTTP 80 / HTTPS 443. The fetched API page does not mention SNMP.
- Source: https://assets.prod.pim.lightware.com/assets/File-Downloads/Guides-and-Manuals/Application-Note/MX2_security_white_paper.pdf
- Source: https://www.lightware.com/en/support/open-api

## ServiceNow use

Use SME 100 community `public` and the printed private default `private` only for that encoder. Use VN-Matrix 200 and VN-Matrix 300 community `public` after confirming the live community. Use AM-100 communities `public` and `private` only for that AirMedia model. Do not assume a 4-Series processor answers SNMP until SNMP is enabled and a manager is defined. Do not classify AT-OME-SW32 or MX2-HDMI20 as SNMP agents from the sources checked here.
