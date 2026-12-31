# Planar WallDirector SNMPv3, Absen K V3 manual without SNMP, and Absen-hosted NovaStar H Series SNMP toggle

SNMP identification notes for ServiceNow Discovery. Pull request #14 head `2cf53b37` was current before this commit. This commit does not change Planar MIB files, NovaStar OID files, or `OID/README.md`.

## Planar WallDirector-RPS and Video Controller

- PEN: 19125.
- User interface guide 020-1341-00K says the master component acts as the MIB for the system. UDP 161 is used for queries and UDP 162 is used for traps.
- The SNMP Settings dialog is available to the Admin user. The illustrated dialog shows Enable SNMP v3 Agent unchecked and status SNMP agent stopped. The guide says checking the box enables communication with the SNMP manager.
- Security model is User Based USM. Authentication protocols are MD5 and SHA. Privacy protocols are DES and AES. The guide does not print a default SNMPv3 username or password.
- The MIB downloaded from the controller is named `DISPLAY-MIB-TRAPS.txt`. That file was not retrieved in this pass.
- Default master IP is `192.168.0.12`. Default username is `admin`. The default password is the serial number.
- Do not use the UltraLux community `public` for WallDirector SNMPv3.
- Source: https://www.schneider-digital.com/wp-content/downloadcenter/Tools_Ressourcen/PLANAR/LED_Control_Software/PLANAR%20_WallDirector-RPS_and_Video-Controller_UIGuide.pdf

## Absen K V3 Series

- PEN: 54733.
- K V3 Series user manual V202407 describes module monitoring for receiving-card temperature and voltage, module current, and cable status. The fetched manual text does not mention SNMP.
- Source: https://www.absen.com/wp-content/uploads/2025/06/K-V3-Series-User-Manual-V202407-K-V3-Series-User-Manual-V202407.pdf

## Absen-hosted H Series manual

- The PDF hosted on the Absen shop is a NovaStar H Series Video Wall Splicers user manual. The cover names www.novastar.tech.
- The manual says SNMP can be enabled or disabled for the current device. When enabled, device and card status and alarm information can be obtained through the standard MIB library. The manual points to H Series Video Wall Splicer SNMP Protocol Instructions. The fetched manual text does not print a community.
- Those H Series OIDs are already indexed under NovaStar PEN 319. Do not create an Absen PEN from this manual.
- Source: https://shop.absen.com/cdn/shop/files/novastar-current-h-series-manual.pdf?v=3448139272677865916

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
