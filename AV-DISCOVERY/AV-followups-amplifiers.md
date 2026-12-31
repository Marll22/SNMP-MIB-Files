# Amplifier follow-ups

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources. Empty fields mean the checked source did not publish that value.

## LEA Professional

- Notes: Connect Series API documents TCP port 4321 and a WebSocket API. The Network Connect manual checked does not mention SNMP. LEA-MIB under enterprise 14841 belongs to LEA (leacom.fr), a different organization.
- Source: https://leaprofessional.com/wp-content/uploads/2020/10/LEA-Open-API-TCP-Protocol-October-2020.pdf
- Source: https://leaprofessional.com/wp-content/uploads/2021/09/Network-Connect-Series-Manual-7-25.pdf

## Linea Research

- Notes: TIPI protocol documents TCP port 51456 and serial control. System Engineer is the monitoring application. SNMP is not mentioned in the TIPI document or System Engineer manual checked.
- Source: https://linea-research.co.uk/Downloads/Brochures/Tipi%20Protocol%20V1.04%20RHM.pdf
- Source: https://linea-research.co.uk/Downloads/Manuals/System_Engineer_8_User_Manual-pdf-en.pdf

## dbx DriveRack and BSS Soundweb London

- Notes: DriveRack PA2 monitoring projects use a text console on TCP 19272. Soundweb London uses London Direct Inject on TCP 1023 and HiQnet on 3804. Those sources do not document a private SNMP MIB. CobraNet London frames can still use the Peak Audio MIB already in this repository.
- Source: https://github.com/TilmannF/pa2_exporter
- Source: https://help.harmanpro.com/general-london-inquiries/soundweb-london-third-party-control

## Xilica

- Notes: Solaro and Gio third-party control uses a text protocol. The Solaro guide checked does not document SNMP.
- Source: https://support.xilica.com/en/articles/10443330

## Community ALC

- Notes: ALC installation guide documents ArmoniaPlus, Dante, and GPIO fault contacts. SNMP is not mentioned in that guide. Powersoft documents SNMP for several Powersoft amplifier families; that does not by itself prove an ALC answers the Powersoft MIB.
- Source: https://products.biamp.com/api/media/file/biamp_installation_guide_community_alc_may22_8340.pdf

## Danley, MC2 / XTA, NEXO, Pascal, Stewart Audio, Camco

- Danley DNA Pro uses System Engineer / ObCom. DSA amplifiers use a web UI. SNMP is not mentioned in the manuals checked.
- MC2 Delta manuals document AudioCore, USB, Ethernet, and RS485. SNMP is not mentioned. IANA PEN 63330 is registered to a person named MC2 and was not treated as MC2 Audio.
- NEXO NXAMP control uses NeMo. NXAMP documents checked do not mention SNMP. IANA PEN 3933 is NEXO.
- Pascal PX and IP series document Pascal Audio Manager, ZoneControl, and an API. SNMP is not mentioned in the product pages checked.
- Stewart Audio FLX-E and MC850 use a binary TCP API on ports 50000-50009. DPA-220 uses a web server and SARCI API. SNMP is not mentioned in those manuals.
- Camco Vortex remote control uses CAI and EtherCAI on TCP port 9000. SNMP is not mentioned in the remote-control pages checked.
- Source: https://www.danleysoundlabs.com/wp-content/uploads/2021/12/Danley-Sound-Labs-DNA-Pro-Amplifier-Manual.pdf
- Source: https://dynaudio.com/hubfs/Manuals/MC2-DELTA-80DSP-Manual-V1p04-firmware-1p30.pdf
- Source: https://www.nexo-sa.com/wp-content/uploads/NEXO-NeMo-User-Guide-v3.1-en-r04e.pdf
- Source: https://www.pascal-audio.com/products/px4000-4
- Source: https://stewartaudio.com/wp-content/uploads/2021/07/MC850-Operation-Manual-Rev-J.pdf
- Source: https://www.camcoaudio.com/old_website/remote_control.html

## ServiceNow use

Do not add SNMP classifiers for these products from the sources checked, except where a later walk shows a Powersoft or other published agent.
