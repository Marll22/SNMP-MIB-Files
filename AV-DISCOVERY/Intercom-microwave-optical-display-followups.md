# Intercom, microwave, optical, and display follow-ups

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are recorded only when a checked source published them. Blank identity fields mean the checked source did not publish that value.

## HME DX wireless intercom

- PEN: 46079. IANA lists HM Electronics, Inc.
- Notes: The DX100, DX121, and DX200 operating instructions describe wireless beltpacks, headsets, and 2-wire or 4-wire intercom connections. The checked manuals do not mention SNMP and do not print a MIB or numeric OID.
- Source: https://www.hme.com/techPdfs/400G748A.pdf
- Source: https://www.hme.com/techPdfs/400G749B.pdf
- Source: https://www.hme.com/techPdfs/400G750.pdf

## Hollyland Solidcom and Eartec

- Notes: The Solidcom C1 Pro Roaming Hub manual describes webpage, mobile app, LAN, and 4-wire control. The checked manual does not mention SNMP. No Eartec SNMP MIB or manual SNMP statement was found in this pass.
- Source: https://download-hollyland.oss-us-east-1.aliyuncs.com/User_manual/SOLIDCOM%20CI%20PRO-ROAMING%20HUB/User%20Manual/Solidcom%20C1%20Pro%20-%20Roaming%20Hub%20User%20Manual-English_V1.0.pdf

## Portrait Displays G1

- PEN: 20344. IANA lists Portrait Displays, Inc.
- Notes: The G1 network guide says Calman connects to the generator on TCP port 2101. The checked G1 pages do not mention SNMP and do not print a MIB or numeric OID.
- Source: https://www.portrait.com/resource-center/portrait-displays-g1-network-setup/

## Nippon DX Antenna and Nippon Antenna

- PEN: 11174 Nippon DX Antenna Co., Ltd. 27167 NIPPON ANTENNA CO.,LTD.
- Notes: No public MIB, sysObjectID, or serial OID was found for either registrant. Do not classify headend gear from these enterprise numbers alone.
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## Gigawave, RF Central, and BMS Truck-Coder II

- Notes: The RF Central RFX-RMT manual lists remote monitoring as a future RS-232/RS-485 option and does not mention SNMP. RF Central LLC owns Gigawave US. The BMS Truck-Coder II manual lists embedded web management and RS-232 remote control, and it does not mention SNMP. No public MIB was found for these transmitters.
- Source: https://fccid.ai/m/38c5d9736cf557bea0f11cab23d723d0e85744d792c6771053d88e52e918eb74.pdf
- Source: https://fccid.ai/m/5df6843c023033b4fd9d9ef900c953980171ec3ddeee07e578c980ff1d290fec.pdf

## METRObility, Salira, and Red-C Optical

- PEN: 10527 METRObility Optical Systems, Inc. 8529 Salira Optical Network Systems, Inc. 22468 Red-C Optical Networking.
- Notes: The METRObility CenturyStack 8100 manual says the managed hub supports SNMP, RMON groups 1, 2, 3, and 9, community setup, and trap receivers. The manual does not print a private enterprise OID or serial OID. A Salira product note says the Salira 2000 access manager integrates with SNMP, TL-1, and CORBA. No public Salira MIB was found. A 2009 Lightwave note says the Red-C UltraSpan inline amplifier can be managed with SNMP or a web GUI over the optical supervisory channel. No public Red-C MIB or numeric OID was found.
- Source: https://manuzoid.com/manuals/Y8rQp-METRObility%20Optical%20Systems%208100%20User's%20Manual
- Source: https://www.zohocorp.com.cn/webnms/webnms/salira.html
- Source: https://www.lightwaveonline.com/optical-tech/transport/article/16667759/red-c-intros-ultraspan-inline-amplifier

## Dow-Key and Millennium Microwave

- PEN: 28511 DowKey Microwave. 12048 Millennium Microwave Corporation.
- Notes: A Dow-Key capability guide lists Ethernet remote control with an HTTP server or SNMP v1/v2 on switch matrices. The Ethernet application note documents SCPI commands and does not print SNMP OIDs. No public Dow-Key MIB was found. No Millennium Microwave MIB or SNMP manual was found. Do not classify these products from the enterprise number alone.
- Source: http://www.tms-elektronik.com/images/content/files/Dowkey.pdf
- Source: https://www.mpgdover.com/content/dam/mpg/documents/manuals/ethernet_software_configuration-DKM.pdf
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## ServiceNow use

Do not create SNMP classifiers for HME DX, Hollyland Solidcom, Eartec, Portrait G1, Gigawave RFX-RMT, or BMS Truck-Coder II from the sources checked. For METRObility, Salira, Red-C, Dow-Key, Nippon DX Antenna, Nippon Antenna, and Millennium Microwave, record the enterprise number only as a lead and confirm a live sysObjectID or private model object before classifying the device.
