# 5601MSC trap defaults, 7800FC WebEASY login, 5700MSC-IP SNMP enable, NV9000 SNMP agents, and ULTRIX-FR12 community

SNMP identification notes for ServiceNow Discovery. Pull request #14 head `3c475f9b` was current before this commit. This commit does not change PR #14 files, Ross MIB or OID files, or `OID/README.md`.

## Evertz 5601MSC traps and engineering password

- PEN: 6827.
- The 5601MSC instruction manual page 104 says the unit can send traps for 13 events. All traps except the Frequency Reference failure are disabled by default. Named events include frequency reference, time reference, jam traps, fan failures, power-supply failures, hardware failure, over-temperature, and GPI 1 and GPI 2.
- The 5601MSC manual version 2.2 says the engineering menu default password is `5601`.
- Source: https://www.manualslib.com/manual/3327169/Evertz-5601msc.html?page=104
- Source: https://www.scribd.com/document/668601374/5601MSC-Manual-2v2

## Evertz 7800FC WebEASY login

- PEN: 6827.
- The 7800FC manual says the WebEASY login and password both default to `customer`. The home page lists SNMP v1 community strings and trap destinations. Factory community defaults remain `public` and `private`, as already recorded.
- Source: https://evertz.com/resources/manuals/?id=109

## Evertz 5700MSC-IP

- PEN: 6827.
- The 5700MSC-IP user manual version 0.2 says the chassis houses a 7801FC-IRD frame controller and a 7800MSC-10G master clock board. SNMP is disabled by default. The engineering menu default password is `5700`. The frame port should be used as the primary management interface. The manual says to contact Evertz customer service for a MIB. Factory community strings were not printed. Do not copy the 7801FC community defaults onto this clock until a 5700MSC-IP source prints them.
- Source: https://manualzz.com/doc/80510395/evertz-5700msc-ip-user-manual

## Grass Valley NV9000 SNMP agents

- PEN: 14906.
- The NV9000-SE Utilities v5.0 guide page 125 says the Grass Valley SNMP option has four agents: master agent, NV9000 sub-agent, router sub-agent, and master control sub-agent. The NV9000 agent provides system traps, router traps, and control panel traps. The guide points to application note AN0012-03. The fetched page does not print a factory community. Search text that calls the default `public` was not confirmed on that page.
- Source: https://www.manualsdir.com/manuals/796583/grass-valley-nv9000-se-v50.html?page=125

## Ross ULTRIX-FR12

- PEN: 27399.
- The ULTRIX-FR12 User Guide revision 14, dated October 15, 2026, software version 7.5, says the default SNMP Community Name is `ultricore`. SNMP requires the Ultricore-SNMP license. The agent uses SNMP version 2. A maximum of six trap destination strings are displayed at one time.
- Pull request #14 already changes Ross MIB and OID files.
- Source: https://documentation.rossvideo.com/files/Manuals/Routers/Ultrix/User%20Guides/ULTRIX-FR12%20User%20Guide%20%282101DR-604%29.pdf
