# MediorNet, Lawo, VB330, Platinum MX, Anritsu, and EXFO notes

SNMP identification notes for ServiceNow Discovery. Pull request #14 head `ed53b7e9` was current before this commit. That branch updates `OID/README.md` and other OID indexes. This commit does not change those files, Harris MIB files, or `OID/README.md`.

## Riedel MediorNet

- PEN: 23056. IANA lists Riedel Communications GmbH & Co. KG.
- Serial OID: the stored `RIEDEL-MEDIORNET-MIB` defines `serialNumber` at `1.3.6.1.4.1.23056.2.9`. The object description is the Riedel serial number of the frame.
- Firmware OID: the same module defines `packageVersion` at `1.3.6.1.4.1.23056.2.5`. The object description is the MediorNet package version installed on the frame. This is firmware, not a model OID.
- Other useful OIDs: `guid` `.2.2`; `name` `.2.3`; `location` `.2.7`; `fanSpeed` `.2.10`; `temperature` `.2.11`. The stored module does not define an object named `nodeType`.
- SNMP versions: the MediorNet User Manual 2.00.0 says the SNMP interface is on UDP port 161, provides read-only access via SNMPv2, implements the SNMP v2c standard, and can only be used for polling. The manual says no traps will be sent.
- Notes: The same manual says Activate Selected enables the protocol on the selected frame, and that the MIB file can be downloaded from the HTML site of the MediorNet frame. The fetched manual text does not print a factory community string. LibreNMS detection by sysObjectID prefix `.1.3.6.1.4.1.23056.2` remains the existing catalog row. Do not treat `.2.5` as a serial OID.
- Source: https://impact-even.com/userfiles/files/telechargement/video/riedel_grillemicron_manuel.pdf
- Source: R/Riedel Communications GmbH & Co. KG/RIEDEL-MEDIORNET-MIB.mib

## Lawo HD Core and vSNMP

- PEN: 14859. IANA lists Lawo AG. IANA 47720 is LAWO Informationssysteme GmbH.
- Notes: The Nova73 HD product page says the router has an integrated web server and SNMP for system diagnosis. The DataMiner Lawo HD Core connector polls Nova73 HD and mc2 series HD cores over SNMP. Connector defaults are get community `public` and set community `private`. Those are connector defaults. The connector page does not print a default UDP port, a MIB filename, or numeric OIDs.
- Notes: The vSNMP connecting page says the default UDP ports are 161 for receiving SNMP requests and 162 for sending SNMP traps. Read Community and Write Community can be changed. The fetched page does not print the default community names. vSNMP is a manager of third-party devices. The trap page says the recommended trap destination is multicast group `224.161.22.1` on port 162. The installation page says the firewall must allow UDP 161 and 162, plus TCP and UDP ports 12200 to 12211. The MIB page says vSNMP contains a standard library of about 300 MIB modules. None of these pages say that a Lawo console answers SNMP, and none print a Lawo sysObjectID.
- Source: https://lawo.com/products/nova73-hd/
- Source: https://docs.dataminer.services/connector/doc/Lawo_HD_Core.html
- Source: https://docs.lawo.com/vsm-ip-broadcast-control-system/vsnmp-user-manual/vsnmp-connecting-to-a-device
- Source: https://docs.lawo.com/vsm-ip-broadcast-control-system/vsnmp-user-manual/vsnmp-working-with-device-classes
- Source: https://docs.lawo.com/vsm-ip-broadcast-control-system/vsnmp-user-manual/vsnmp-installation
- Source: https://docs.lawo.com/vsm-ip-broadcast-control-system/vsnmp-user-manual/vsnmp-managing-mib-files

## Bridge Technologies VB330

- PEN: 24562.
- Model OID: existing catalog value `modelId` / `probeHardware` `1.3.6.1.4.1.24562.10`.
- Notes: The VB330 10G Probe User Manual for software release v5.6 says the SNMP community string can be changed, and that trap destinations 1 to 3 receive SNMP traps. Setting a destination to `0.0.0.0` disables SNMP trap transmission. Setup Security Ports says Enable SNMP defaults to on. If SNMP is disabled, no MIB is available on port 161, and SNMP traps are still sent on port 162. The fetched manual text does not print a factory community name. DataMiner VB Probe Series connector defaults of get `public` and set `private` are connector defaults.
- Source: https://www.profiber.eu/files/produkty/monitorovacie_systemy/dohlad_digitalnej_televize/1RU_sondy/VB330/Manual/vb330-5.6.0-4.pdf
- Source: https://docs.dataminer.services/connector/doc/Bridge_Technologies_VB_Probe_Series_Technical.html

## Imagine Communications Platinum MX and Platinum routers

- PEN: 29286 for Imagine Communications. Older Selenio notes also use PEN 290.
- Notes: The Platinum MX datasheet lists protocol support for Magellan CCS, SNMP, and third-party vendors. Ordering information lists `PT-SNMP-128` as an SNMP license per 128 inputs and outputs. The datasheet does not print community strings, a MIB filename, or numeric OIDs.
- Notes: The Platinum Frame and Modules Installation and Operation Manual, Edition AF, says SNMP is routed directly to the frame and that no gateway is required. The frame parameter table says CPU Id is the PT-RES serial number and allows licensing for options such as SNMP. The fetched manual text does not print a factory community.
- Notes: The DataMiner Imagine Communications Platinum Router connector uses SNMP in range 1.1.2.x on port 161 by default. Get and set communities are shown as examples `public` and `private`. Those examples are not labeled as factory defaults. The Harris Platinum Router connector page says the default get community is `public` and the default set community is `private`, with port 161 by default. Those are connector defaults. A 2020 forum post says a Platinum MX did not expose MIBs at `/mibs/`. Public Platinum MIB files were not retrieved.
- Source: https://imaginecommunications.com/content/uploads/2024/11/Platinum-MX-Datasheet.pdf
- Source: Platinum Frame and Modules Installation and Operation Manual, Edition AF, November 2018
- Source: https://docs.dataminer.services/connector/doc/Imagine_Communications_Platinum_Router.html
- Source: https://docs.dataminer.services/connector/doc/Harris_Platinum_Router.html

## Anritsu

- PEN: 1151. IANA lists Anritsu Corporation.
- Notes: The MS2720T SCPI programming manual describes remote control over Ethernet or USB and does not mention SNMP. The MT1000A, MT1100A, and MT1040A remote scripting manual describes SCPI commands and does not mention SNMP. The MS27100A product page describes an integrated web server and Ethernet discovery, and the fetched page text does not mention SNMP. No public Anritsu broadcast MIB file or numeric OID was found in this pass. Do not invent objects under `1.3.6.1.4.1.1151`.
- Source: https://dl.cdn-anritsu.com/en-us/test-measurement/files/Manuals/Programming-Manual/10580-00341K.pdf
- Source: https://dl.cdn-anritsu.com/en-au/test-measurement/files/Manuals/Operation-Manual/MT1000A/MT1000A_MT1100A_MT1040A_Remote_Scripting_Operation_Manual_English_17_0.pdf
- Source: https://www.anritsu.com/en-us/test-measurement/products/ms27100a

## EXFO

- PEN: 6718. The repository IANA CSV names PEN 6718 `Exfo Fiber Optic Test Equipment`. IANA 5051 is Brix Networks.
- Notes: The BV-2000V spec sheet lists SNMP or XML export of real-time measurements, and says EXFO Vision Live Monitoring offers SNMP trapping. The BV-2100V spec sheet lists SNMP multi-destination trapping. The Brix 1000 Verifier spec sheet lists SNMP Agent v1 and v2c, and SNMP MIB II, Ethernet MIB, and EtherStats. IBM Netcool documentation names MIBs `BRIX-VERIFIER-MIB` and `BRIXWORX-SERVER-MIB` for EXFO Service Assurance BrixWorx 7.1. A GitHub code search for those module names returned no public file. The checked spec sheets do not print community strings or numeric OIDs.
- Source: https://www.exfo.com/contentassets/2721369389514cf898587ec02df5cce3/exfo_spec-sheet_bv-2000v-v3_en.pdf
- Source: https://www.exfo.com/contentassets/8f13083fc71845df838dffb6f6af2c67/exfo_spec-sheet_bv-2100v-v2_en.pdf
- Source: https://www.exfo.com/contentassets/0285f28e0c534a1a88ed257f68acf6c7/exfo_spec-sheet_brix-1000-series-verifier_en.pdf
- Source: https://www.ibm.com/docs/en/netcoolomnibus/noversion?topic=sources-exfo-event

## Dataton WATCHOUT

- Notes: The WATCHOUT 7 network configuration page lists HTTP ports 3017 to 3025, OSC, Art-Net, NTP, PTP, multicast discovery on 239.2.2.2 ports 3011 and 3012, and mDNS. UDP 161 is not listed. IANA 7860 is Datatone Ltd, which is not confirmed as Dataton.
- Source: https://docs.dataton.com/guide/watchout/getting-started/network-configuration.html

## ServiceNow use

Classify MediorNet from sysObjectID prefix `.1.3.6.1.4.1.23056.2` only after a walk confirms that value, then read `serialNumber` and `packageVersion`. Do not add a Lawo, Platinum, Anritsu, or EXFO System OID row until a walk records a sysObjectID. Treat DataMiner community values as connector defaults unless a vendor manual prints the same factory community.
