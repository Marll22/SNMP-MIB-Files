# 7thSense Delta, CalAmp Viper, Witcom, and remaining IANA AV registrants

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are recorded only when a checked source published them. Pull request #14 head `6de18fd1` was unchanged during this pass.

## 7thSense Delta Media Server

- PEN: no 7thSense PEN was confirmed in the IANA file checked.
- Notes: The Delta Media Server port list names TCP 23, 7001, UDP discovery and control ports, OSC, Art-Net, and Dante ports. UDP or TCP 161 and 162 are not listed. Delta Web Service exposes HTTP status under `/api/deltamonitor/`. Medialon Manager, also documented on the 7thSense portal, includes an SNMP manager module that polls other devices. That module is not a Delta device agent. No Delta MIB was found.
- Source: https://portal.7thsense.one/user-guides/M685-systems-comms-ports/ports_ports-used.html
- Source: https://portal.7thsense.one/medialon-help/mxmMedialonSNMP.html

## CalAmp Viper SC and Viper SC+

- PEN: 3732. IANA lists Calamp Wireless Networks Inc, formerly Dataradio Inc.
- sysObjectID: not published in the sources checked
- Notes: The Viper SC+ manual says the radio is compatible with SNMPv2c. The SNMP agent default setting is Disabled. The Diagnostics SNMP tab offers a Download mibs.zip link. The zip is documented to contain `dataradio-regs.MIB`, `1213.MIB`, and `Viper_scx.mib`. The manual prints enterprise root `1.3.6.1.4.1.3732` for `dataradio`. It does not print a serial OID. Read and read-write community passwords are required, and the manual says those passwords are separate from the web-interface password. No factory community string was printed. A public copy of the three MIB files was not retrieved. GitHub code search for `Viper_scx` and `dataradio-regs` in this repository returned no file. oid-base lists the enterprise root and does not list child objects.
- SNMP versions: SNMPv2c
- Source: https://help.calamp.com/files/references/manuals/Viper_SC_User_Manual.pdf
- Source: https://oid-base.com/get/1.3.6.1.4.1.3732

## Grass Valley NV9000 SNMP option

- Notes: The NV9000-SE Utilities guide says the Grass Valley SNMP option has four agents: a Grass Valley master agent, an NV9000 sub-agent, a Grass Valley router sub-agent, and a Grass Valley master control sub-agent. The NV9000 agent provides system traps, router traps, and control panel traps. The guide points to application note AN0012-03 and does not print numeric OIDs. K2 manuals say MIB files come from the Grass Valley Developers site. The product download page requires login for the complete list. GitHub code search for `gvg-reg.mi2` and `GVG-ELEMENT-MIB` returned no file. The existing NVISION NV9000 identification row remains the discovery record.
- Source: https://www.manualsdir.com/manuals/796583/grass-valley-nv9000-se-v50.html?page=125
- Source: https://wwwapps.grassvalley.com/manuals/k2_summit_v10.1.3/core/x-cc/content/topic/k2/spec/r_MIBK2ClientGrassValleySpec.html

## Witcom WitLink radios

- PEN: 2393. IANA lists Witcom Innovative Radio Systems.
- Notes: The WitView product note says each WitLink IDU has an embedded SNMP agent implementing MIB-II, E1/DS1 and E3/DS3 MIBs, and private WitLink MIB extensions. The note does not print numeric private OIDs or a MIB filename. oid-info lists zero published children under 2393. No public WitLink MIB was found.
- Source: https://www.wirelessnetworksonline.com/doc/witview-network-management-0001
- Source: https://oidref.com/1.3.6.1.4.1.2393

## IANA AV registrants with no public MIB found

- McKinney Lighting & Sound, PEN 2033. oid-info lists the enterprise root and no child objects. No public MIB was found. Source: https://oidref.com/1.3.6.1.4.1.2033
- WK Audiosystems BV, PEN 4675. oid-info lists the enterprise root and no child objects. No public MIB was found. Source: https://oidref.com/1.3.6.1.4.1.4675
- Productions Medialog Inc., PEN 2214. oid-info lists zero children. No public MIB was found. Source: https://oid-base.com/get/1.3.6.1.4.1.2214
- Baystate Sound & Recording, PEN 2408. No public MIB was found. Source: https://oidref.com/1.3.6.1.4.1.2408
- DK Digital Media, PEN 1837. No public MIB was found. Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers
