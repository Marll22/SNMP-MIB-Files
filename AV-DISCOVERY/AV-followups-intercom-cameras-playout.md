# Intercom, camera, encoder, and playout follow-ups

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## Green-GO

- PEN: no Green-GO registration was found in the IANA enterprise file checked
- Notes: The network guide lists multicast and broadcast on UDP 5810, device scan and firmware traffic on UDP 6464, and OSC for scripting. SNMP is not listed. No MIB file was found.
- Source: https://manual.greengoconnect.com/en/guides/network/
- Source: https://manual.greengoconnect.com/en/scripting/osc/

## Medialon and 7thSense

- PEN: no Medialon registration was found in the IANA enterprise file checked
- Notes: The Medialon SNMP MxM is an SNMP manager based on Net-SNMP. It supports v1, v2c, and v3 and loads a third-party MIB to poll another device. The help page does not publish a Medialon device MIB.
- Source: https://portal.7thsense.one/medialon-help/mxmMedialonSNMP.html

## AIDA Imaging

- PEN: no AIDA Imaging registration was found in the IANA enterprise file checked
- Notes: PTZ IP and NDI manuals list IP, HTTP, RTSP, RTMP, ONVIF, VISCA over IP, and NDI. SNMP is not listed. Default camera address in the checked manual is 192.168.1.188.
- Source: https://aidaimaging.com/wp-content/uploads/2021/05/AIDA-IPNDI-PTZ-manual-V3.1.pdf

## Datavideo

- PEN: no Datavideo registration was found in the IANA enterprise file checked
- Notes: NVS-33 and NVS-35 manuals document the IP Finder utility and HTTP control. The NVS-33 manual gives default fixed IP 192.168.1.60. The NVS-35 manual gives default fixed IP 192.168.1.200. SNMP is not listed in those manuals or the HTTP command page.
- Source: http://resource.datavideo.com/Instruction_Manuals/NVS-33_E9_A5_EN.pdf
- Source: https://www.bhphotovideo.com/lit_files/1087242.pdf
- Source: https://datavideo.com/us/protocol/90/http-control-commands
- PTC-140 and PTC-285 manuals checked in a later pass document DVIP, VISCA, and ONVIF. The fetched manual text does not mention SNMP. PTC-140 default IP printed is 192.168.5.163.

## Amino Communications

- PEN: 6922, Amino Communications Ltd
- Notes: Public set-top configuration guides checked describe `STBremoteconf` and local settings. Those guides did not publish a MIB, sysObjectID, or community string. No public Amino MIB file was found.
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers
- Source: http://www.snazzi.multinet.ro/Amino_STB_Support/Documentation/Amino_Configuration_Guide_113.pdf

## NewTek

- PEN: no NewTek registration was found in the IANA enterprise file checked
- Notes: The January 2022 automation and integration guide documents NDI, TCP/IP macros, and HTTP. It says `http://<system>/version` returns product model, product name, and software information. SNMP is not listed. No public NewTek MIB was found.
- Source: http://shop.disksystems.cz/documents/vntk358/cs/verejne/automation%20and%20integration%20guide.pdf

## Magewell, Teradek, BirdDog, Lumens, Marshall, Roland, Decimator, and RGB Spectrum

These manufacturers were already recorded in earlier discovery notes. This pass rechecked public manuals and download pages and did not find a new public MIB file.

- Magewell Ultra Stream documentation publishes an HTTP API and multicast discovery on 239.255.255.250 port 2538. Source: https://www.magewell.com/api-docs/ultra-stream-api/get-start/discover-device.html
- Teradek developer documentation publishes REST `/api/v1/system/info` for model, serial, and firmware. Source: https://teradekdev.com/docs/api-reference/2.25
- BirdDog port documentation lists HTTP 80, REST 8080, and VISCA over IP UDP 52381. SNMP is not listed. Source: https://desk.birddog.tv/portal/en/kb/articles/network-ports-required-by-birddog-cameras-and-converters
- Kiloview E3 firmware notes for version 1.26, released 2026-08-07, say preset import and export now include SNMP settings. The E3 user manual checked documents web login with default username and password `admin` and does not publish a MIB or community string. Source: https://www.kiloview.com/en/download/e3-firmware-downloadlatest-11/
- Source: https://enstatic.kiloview.com/wp-content/uploads/2025/08/User-Manual_E3.pdf
