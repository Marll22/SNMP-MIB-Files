# Maxell CP-X3030WN community public, Promethean PRM-30 communities, Dukane MIB download, and projector rechecks

SNMP identification notes for ServiceNow Discovery. Pull request #14 head `2cf53b37` was current before this commit. This commit does not change PR #14 files, Hitachi MIB files, Maxell files, or `OID/README.md`.

## Maxell CP-X3030WN and CP-WX3030WN

- PEN: 50545.
- The Japanese network manual for CP-X3030WN and CP-WX3030WN says the SNMP community name factory setting is `public`. The community name can be up to 64 half-width alphanumeric characters. SNMP port open, trap address, and trap enable are set in Projector Web Control. A network restart is required after the community name changes.
- The English MP-JW3501/MP-JW3511 network guide documents community name, MIB download, MIB-II sysName, sysLocation, and sysContact. The fetched English guide does not print a factory community. Do not copy the CP-X3030WN `public` default onto every Maxell model.
- Source: https://proj-support.maxell.co.jp/jp/service/pdf/CP-X3030WN_m_network_00jpn1.pdf
- Source: https://res.cloudinary.com/iwh/image/upload/q_auto,g_center/assets/1/26/Maxell-MPJW3511-NetworkGuide.pdf

## Promethean PRM-30

- The PRM-30 network manual text says the projector allows Refer read-only access only. Community name refer default is `public`. Trap community default is `public`. Up to 10 trap addresses can be registered.
- The separate PRM-30 projector owner's manual points to the Network Set-up and Operation manual for LAN details. ActivPanel notes already on this branch remain separate from this projector.
- Source: https://sc-journal.com/view/1024981/promethean-prm-30-owner-s-manual-58/

## Dukane Hitachi-built projectors

- The Dukane 8928B family manual says those models are manufactured by Hitachi and use the same firmware. Equivalent Hitachi models include CP-X2541WN and CP-WX4041WN. Port Settings can download a MIB file, enable the SNMP port, and set a trap address. Community name can be up to 64 alphanumeric characters.
- The fetched Dukane manuals do not print a factory community name. Do not assume `public` from the Hitachi relationship unless a Dukane manual prints it.
- Source: https://www.projectorcentral.com/pdf/projector_manual_1518.pdf

## Sanyo PLC-XM100 and PLC-XM150, Boxlight, and ASK Proxima

- The Sanyo PLC-XM100/PLC-XM150 network manual says Refer community default is `public` and trap community default is `public`. Access is read-only.
- The Boxlight BL-WX25NU/X25NU manual and the Boxlight AL series manual fetched in this pass do not mention SNMP. Christie community defaults are not applied to these Boxlight manuals.
- The ASK Proxima C160/C180 and C410 manuals describe RJ45 network settings and do not mention SNMP. The ASK Proxima E3000 series manual text fetched in this pass does not mention SNMP.
- Source: https://www.audiogeneral.com/Sanyo/plcxm150_network.pdf
- Source: https://www.manuallib.com/download/pdf14/BOXLIGHT-BL-WX25NU-X25NU-SER-IES-USER-MANUAL.PDF
- Source: https://www.boxlight-asia.com/files/Boxlight%20AL_series_UM_English-211012.pdf
- Source: http://www.manuallib.com/download/ASK-PROXIMA-C160-C180-USER-MANUAL.PDF
- Source: https://www.fixyourdlp.com/manuals/fp/ask/ASK-C410-Projector-Lamp-User-Manual.pdf
