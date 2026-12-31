# Wireless microphones and additional broadcast devices

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources.

## Lectrosonics

- Notes: DR receiver programming references document a text request-response protocol and a web interface on port 80. SNMP is not listed.
- Source: https://lectrosonics.com/wdsupport/WebHelp/dr/protocol/dr_cmd_proto.html

## Audio-Technica

- Notes: Wireless IP control specifications document TCP ports 17300 or 17200 and UDP notifications on port 17000. SNMP is not listed in the protocol documents checked. No Audio-Technica PEN was confirmed in the IANA file search performed for this note.
- Source: https://docs.audio-technica.com/all/WirelessSystem_IP%20Control_Protocol_Specifications_110_web_EN_231229.pdf

## Wisycom

- Notes: Wisycom Manager monitors receivers over Ethernet with the Wisycom Remote Protocol. SNMP is not listed.
- Source: https://wisycom.com/product/wisycom-manager/

## Glensound

- PEN: 17571
- Notes: The GS-PAS001 manual says the base station can send SNMP traps for power-supply, link, and microphone alarms. Trap destination is set in the web interface. Numeric trap OIDs and a MIB file were not published in the manual.
- Source: https://glensound.co.uk/assets/library/529f4bad8b3e0-GS-PAS001%20Manual%20V1.pdf

## Dataton WATCHOUT and 7thSense

- Notes: WATCHOUT 7 network documentation lists HTTP ports 3017 through 3025, OSC, Art-Net, PTP, and legacy protocol ports. SNMP is not listed. 7thSense documents a Medialon SNMP MxM that polls other devices. That module is an SNMP manager and does not publish a 7thSense device MIB.
- Source: https://docs.dataton.com/watchout-7/appendices/network.html
- Source: https://portal.7thsense.one/medialon-help/mxmMedialonSNMP.html

## Cobalt Digital

- PEN: 29693
- sysObjectID: a LibreNMS community post used 1.3.6.1.4.1.29693.1.9223 for a Cobalt 9223 setup. That value is a user report, not a vendor MIB statement.
- Notes: Cobalt openGear and 9223 manuals say the Admin page downloads a MIB zip that includes the unit MIBs plus Ross Video and openGear MIBs. Frame SNMP is a licensed option on the network controller and uses SNMP v1 or v2c on port 161. The 8310 manual says the license is requested with the 8-character hardware ID. Pull request #14 stores Cobalt MIB files, including `cobaltHPFBoardSerial` `1.3.6.1.4.1.29693.2.1.2.1.8`. This branch did not copy those files. Ross Video openGear MIBs are already stored under `R/Ross Video`.
- Source: https://cobaltdigital.com/wp-content/uploads/2025/02/9223-9223-SA-BBG-1123-ENC-OM_V3.2.0_2.pdf
- Source: https://community.librenms.org/t/snmp-os-mibs/11354
- Source: https://documentation.rossvideo.com/files/Manuals/Signal%20Processing/openGear/MFC_OG3.pdf

## Snell / SAM Sirius 850

- PEN: 7995, Snell & Wilcox Ltd
- Notes: The DataMiner connector is SNMP-based on port 161 and documents input, output, power-supply, and fan tables. Connector defaults of community public and private are connector defaults, not confirmed factory defaults. No public MIB file was retrieved. Vega 30 router OIDs under Pro-Bel PEN 6419 are documented in Pro-Bel-Snell-Vega.md.
- Source: https://docs.dataminer.services/connector/doc/Snell_Wilcox_Sirius_850.html

## Ikegami

- PEN: 15055
- Notes: The OnePack II product page says the frame supports SNMP monitoring and traps, and it lists an MIB object ID PDF. That download is marked as requiring personal-information registration and was not retrieved. The OnePack II catalog lists SNMP monitoring for silence, input-signal presence, video format, sampling frequency, sync, and parity error. The broadcast download page also lists an SNMP trap setup application manual, also marked as requiring personal-information registration. A direct request for download id 21-505 returned HTTP 404. Catalog PDFs on the same page downloaded without that form. An Ikegami IP camera manual documents SNMP v1 and v2 over MIB-2, with trap community example public.
- Source: https://www.ikegami.co.jp/product/detail/21/
- Source: https://sg.ikegami.co.jp/dl/_en/b1572156f369acc293de09d98fa09f7c/

## ServiceNow use

Record a classifier only when a source published a sysObjectID or a stable identification string. For the products above, most sources document a non-SNMP control protocol or a device-hosted MIB that was not publicly retrieved.
