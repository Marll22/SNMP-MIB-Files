# Broadcast audio, contribution, and lighting follow-ups

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources. Empty fields mean the checked source did not publish that value.

## Soundcraft

- Notes: Si and Vi guides document HiQnet remote control. The Vi CobraNet option card is configured through SNMP and uses the Peak Audio CobraNet MIB already in the repository. No Soundcraft console MIB was found.
- Source: https://help.harmanpro.com/sc-si-series/si-series-digital-mixers-faq
- Source: https://www.nt-event.fr/wp-content/uploads/2018/03/Soundcraft_Vi6_UG_V3_manuel_utilisation.pdf

## Belar Electronics

- PEN: 46101
- Notes: FMHD-1 and FMCS-1 manuals document WizWin over Ethernet or serial, including TCP port 10001. SNMP is not listed in those manuals. A reseller page says FMCS-1L supports SNMP. No Belar MIB file was found. Belarc, Inc. PEN 22993 is a different organization.
- Source: http://www.belar.com/Documents/FMHD-1_Operators_Manual.pdf
- Source: http://www.belar.com/Documents/FMCS-1_Operators_Manual_v_2.4.pdf
- Source: https://broadcasterswarehouse.com/product/belar-fmcs-1l/

## ENENSYS

- PEN: 23986
- Notes: DataMiner connectors for SmartGate, InverTS, and Gateway NN6-T2 use SNMP on port 161 with default get community public. The NN6-T2 connector notes say the vendor discontinued the main MIB. The SmartGate connector reads serial, product type, hardware version, and software version, but numeric OIDs were not published. No public MIB file was found.
- Source: https://docs.dataminer.services/connector/doc/Enensys_SmartGate_S2_S2X_Technical.html
- Source: https://docs.dataminer.services/connector/doc/Enensys_Gateway_NN6-T2.html
- Source: https://catalog.dataminer.services/details/c0ce857a-f03f-43be-b7ea-fe97fea09bce

## TVU Networks

- Notes: TVU One and MLink guides document web UI monitoring. The DataMiner VS3500 connector uses the TVU Grid HTTP API. No TVU PEN was found in the IANA file checked. No SNMP MIB was found.
- Source: https://www.tvunetworks.com/manuals/TVU_One_SW_User_Guide_RevA_EN.pdf
- Source: https://docs.dataminer.services/connector/doc/TVU_Networks_VS3500.html

## Sound Devices

- Notes: 8-Series support pages list firmware and user guides. No SNMP MIB or Sound Devices PEN was found in the sources checked.
- Source: https://support.sounddevices.com/hc/en-us/categories/43636534539547-8-Series

## Arrakis Systems

- Notes: Console pages document controller software and Dante Simple IP. Historical AARC-NET notes describe CobraNet, which uses the Peak Audio MIB. No Arrakis PEN or private MIB was found.
- Source: https://www.arrakis-systems.com/arrakis---h-series-controller.html
- Source: https://web.archive.org/web/20110707163231/http://www.arrakis-systems.com/aarcnet.html

## MADRIX

- Notes: AURA, ORION, and STELLA pages document Art-Net, sACN, RDM, and web configuration. SNMP is not listed. No MADRIX PEN was found in the IANA file checked.
- Source: https://help.madrix.com/aura/html/hidd_settings.html
- Source: https://madrix.com/products/stella8

## ENTTEC

- Notes: ODE MK3 API and manuals document HTTP configuration. SNMP is not listed. No ENTTEC PEN was found in the IANA file checked.
- Source: https://cdn.enttec.com/pdf/assets/70407/70407_ODE_MK3_API.pdf
- Source: https://support.enttec.com/user-manuals/ode-mk3

## Unilumin

- Notes: Ucare is described as Unilumin monitoring software for LED screens. No Unilumin PEN or MIB was found. Do not classify Unilumin walls from NovaStar OIDs unless a walk shows that tree.
- Source: https://unilumin.com/news/company-news/led-large-screen-operation-and-maintenance-solutionthe-ucare-platform-software-of-unilumin-was-officially-released.html

## ServiceNow use

Add a classifier only when a sourced sysObjectID or private model OID is listed. For ENENSYS, obtain the device MIB before building a private-OID pattern.
