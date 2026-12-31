# Antenna, microwave, and broadcast registrants

SNMP identification notes for ServiceNow Discovery. These vendors were checked in this pass. Public MIB files were not found unless a note says otherwise.

## ELVA-1 Microwave

- PEN: 50866, ELVA-1 MICROWAVE HANDELSBOLAG
- Notes: PPC-10G and PPC-1000 manuals say the radios support SNMP v1/v2, MIB-II, and a proprietary enterprise MIB. The PPC-10G web manual prints model, software version, and serial number on the operational status page. The enterprise MIB is supplied to customers and was not found as a public download. No product OID was published.
- Source: https://elva-1.com/data/files/Datasheets/EN_PPC-10G_UM_02-2019.pdf
- Source: https://elva-1.com/products/downloads

## Video-Flow

- PEN: 35890, Video-Flow ltd
- Notes: DVG and DVP product pages list SNMP v1/v2, traps, and third-party management. Dataminer connectors use SNMP together with HTTP. No public MIB file or numeric product OID was found.
- Source: https://www.video-flow.com/broadcast
- Source: https://catalog.dataminer.services/details/e717838c-784f-4f3f-8969-a6335b712c4e

## Videoswitch

- PEN: 36164, Videoswitch S.R.L.
- Notes: Videoswitch publishes EPG and multiplexing products and says those products support SNMP alarms. No public MIB or product OID was found.
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## VidOvation

- PEN: 41484, VidOvation - Moving Video Forward
- Notes: VidOvation product pages say Cobalt openGear decoder cards include an SNMP MIB, and that an openGear frame SNMP option is available. Those cards use the Cobalt MIB already tracked with Cobalt Digital. No VidOvation-specific public MIB or product OID under 41484 was found.
- Source: https://www.vidovation.com/product/opengear-snmp-interface-for-system-monitoring-applications/

## Registrants with no public MIB or product OID

- Radionor Communications AS PEN 54179. CRE2 / I-BEAM radios are managed over IP. No public SNMP MIB was found.
- Poynting Antennas PEN 54127. No public MIB or product OID found.
- Image Video PEN 37252. UMD and tally products use the Image Video UMD protocol. No public MIB was found.
- ImmediaTV Corporation, formerly Magenta Video Networks, PEN 33919. No public MIB or product OID found.
- audio data Ton- und Datentechnik GmbH PEN 31195. No public MIB or product OID found.
- PM Microwave Srl PEN 36181. No public MIB or product OID found.
- Sumeru Microwave Communications PEN 51736. No public MIB or product OID found.
- Specialty Microwave PEN 54317. No public MIB or product OID found.
- Media & Broadcast Technologies PEN 31548. No public MIB or product OID found.
- Microwave Photonic Systems PEN 44693. No public MIB or product OID found.
- YAGI ANTENNA INC. PEN 33978. No public MIB or product OID found.
- MOBI Antenna Technologies PEN 51778. No public MIB or product OID found.
- ELPRO VIDEOLABS PEN 33136. No public MIB or product OID found.
- Video Display Systems PEN 33658. No public MIB or product OID found.
- Broadcast Graphics and Control Limited PEN 39709. No public MIB or product OID found.
- Dension Audio Systems PEN 41690. No public MIB or product OID found.
- SL Audio A/S PEN 42292. No public MIB or product OID found.
- GN Audio A/S PEN 49730. No public MIB or product OID found.
- Australasian Audio Engineering PEN 50409. No public MIB or product OID found.
- AUDIO INTEGRATED UNITS MMB GmbH PEN 51140. No public MIB or product OID found.
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## ServiceNow use

Do not classify these registrants from the enterprise root alone unless a later walk records a product sysObjectID. ELVA-1 and Video-Flow devices should be confirmed with a live walk before a private OID is added to a Discovery pattern.
