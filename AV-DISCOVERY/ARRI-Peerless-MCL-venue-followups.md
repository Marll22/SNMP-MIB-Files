# ARRI, Peerless-AV, MCL, and remaining venue follow-ups

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are recorded only when a checked source published them. Pull request #14 head `bcfbd648` was unchanged during this pass.

## ARRI cameras

- PEN: no ARRI or Arnold & Richter PEN was found in the IANA file checked.
- Notes: The ALEXA 35 SUP 6.0.0 manual describes Camera Access Protocol as an IP API for control and monitoring. The CAP server is active by factory default, and the password is configurable. The checked manual text does not mention SNMP. The CAP feature list documents a read-only Camera Serial variable. SKAARHOJ documents CAP on TCP port 5055 and default password `arri`. NIA-1 is an LBUS-to-IP gateway with a web interface; the checked NIA-1 manual text does not mention SNMP.
- Source: https://www.arri.com/resource/blob/403596/9bca057cb6a962cff63484fd092e4b33/alexa-35-sup-6-0-0-user-manual-en-data.pdf
- Source: https://arri.com/resource/blob/364606/ddc1775249ce5524fc8ef127091c58f9/2026-03-arri-camera-access-protocol-cap-feature-list-v1-11-en-data.pdf
- Source: https://wiki.skaarhoj.com/books/device-core-articles/page/arri-camera-shading

## Peerless-AV Xtreme displays

- PEN: no Peerless-AV or Peerless Industries PEN was found. IANA lists Peerless Systems Corp as PEN 2104 and Peerless Clothing Inc. as PEN 68055. Those registrants are different organizations.
- Notes: The XHB5541 user guide says the LAN port supports network control and monitoring, and that model, serial number, and firmware revision are shown in the setup menu and on the web page. Standby Mode must be Active to keep the LAN port powered. Serial control is RS-232C at 38400 baud. The product page lists IP monitoring of temperature, humidity, power draw, orientation, and movement. The checked user-guide text does not mention SNMP. The separate monitoring instructions PDF was not retrieved. Motorized mounts checked are button-controlled and do not document SNMP.
- Source: https://peerless-av.com/_product-assets/en-us/1085439392/User-Manual.pdf
- Source: https://peerless-av.com/products/XHB5541

## MCL TWT amplifiers

- PEN: 29233. IANA lists MCL, Inc.
- Notes: The sat-nms MCL MT driver uses a serial interface. Factory defaults printed there are address 49 and serial settings 9600,E,7,1. The driver reads model and revision over that serial protocol. No public MCL MIB or child OID under 29233 was found. oid-base lists the enterprise root only. Do not use the sat-nms NDSatCom SNMP driver OIDs for MCL amplifiers.
- Source: https://satservicegmbh.de/files/satnms/doc/MNC/drv-manual/device-driver-descriptions-mcl-mt-twta.html
- Source: https://oid-base.com/get/1.3.6.1.4.1.29233

## Brainstorm Multimedia, VIOSO, Screen Innovations, and Switchcraft

- Brainstorm InfinitySet, Aston, and eStudio: Companion controls the suite over WebSocket. Default server port is 55123 and license daemon port is 54200. No Brainstorm Multimedia PEN was found. Brainstorm Internet PEN 18504 and BrainStorm Business Resources PEN 11979 are different registrants. Checked pages do not mention SNMP.
- VIOSO: remote control uses TCP or UDP HTTP-style commands such as `info.htm`. The checked remote-control reference does not mention SNMP. No VIOSO PEN was found.
- Screen Innovations TRO.Y 2: third-party control uses Telnet/JSON on port 23 and HTTP CGI. MAC addresses start with `70:B3:D5`. The checked integration page does not mention SNMP.
- Switchcraft: connector products checked do not publish an SNMP MIB. No Switchcraft PEN was found.
- Source: https://bitfocus.io/connections/brainstorm-suite
- Source: https://www.helpdesk.vioso.com/wp-content/uploads/2020/04/VIOSO-Remote-Control-Reference-3.0.pdf
- Source: https://www.screeninnovations.com/docs/tro-y-2-3rd-party-integration/

## ServiceNow use

Do not add SNMP System OID rows for ARRI, Peerless-AV, Brainstorm, VIOSO, Screen Innovations, or Switchcraft from this catalog. For MCL, record PEN 29233 only as an enterprise registration until a walk or MIB publishes a sysObjectID. Identify ARRI cameras with CAP serial, and Peerless-AV displays from the setup menu or web page.
