# Teracue ENC-400 SNMP support and eyevis eyeCON SNMP event reporting

SNMP identification notes for ServiceNow Discovery. Pull request #14 head `2cf53b37` was current before this commit. This commit does not change PR #14 files or `OID/README.md`.

## Teracue ENC-400-HDMI

- ENC-400-HDMI datasheet lists SNMPv2 among the IP protocols and lists Web GUI, Telnet, and SNMP configuration. The feature table marks SNMP support.
- The fetched datasheet does not print a default community, a MIB filename, or numeric OIDs.
- ManualsLib page 39 of the ENC-400-HDMI user guide reprints the ENC-300 Network/SNMP community text, including default GET community `public` and SET community `private`. That page labels the figure as the ENC-300 encoder. Do not treat that reprinted ENC-300 page as an ENC-400 community default.
- Source: https://zest-technologies.co.uk/wp-content/uploads/2021/03/ENC-400-HDMI_Datasheet_EN.pdf
- Source: https://www.manualslib.com/manual/1192136/Teracue-Enc-400-Hdm-H-264.html?page=39

## eyevis eyeCON

- No eyevis name was found in the IANA enterprise registry checked on 2026-12-31.
- eyeCON V5.1 datasheet lists alarm management and event reporting via email, SMS, TCP/IP, and SNMP. The integration diagram shows a third-party SNMP trap receiver connected to the eyeCON control server.
- The fetched datasheet does not print a community, a MIB filename, a sysObjectID, or numeric OIDs. This is wall-management software event reporting, not a published device MIB.
- Source: https://www.eyevis.fr/media2/datasheet/eyecon/eyevis_eyecon_V5_EN_web.pdf

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
