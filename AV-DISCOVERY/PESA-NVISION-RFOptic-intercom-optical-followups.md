# PESA, NVISION, RFOptic, and remaining intercom and optical follow-ups

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are recorded only when a checked source published them. Pull request #14 head `f70df9cf` updated WING, RADWARE, DCN, Alteon, and PBN files; this branch does not change those files.

## PESA Cheetah matrix switchers

- PEN: 13674. IANA lists PESA Switching Systems, Inc.
- Model OID: the Cheetah 512x512 manual prints `pesaFrameProductId` as `{ pesaFrameEntry 3 }`.
- Serial OID: the same manual prints `pesaFrameSerialNumber` as `{ pesaFrameEntry 4 }`. The inventory table also defines `pesaFrameInvSerialNumber`.
- Firmware OID: the manual prints `pesaFrameSoftwareRev` as `{ pesaFrameEntry 6 }` and `pesaFrameInvSoftwareRev` as `{ pesaFrameInvEntry 6 }`.
- Other useful OIDs: the manual prints `pesaMatrix ::= { pesa 1 }`, `pesaMatrixMibObjects ::= { pesaMatrix 1 }`, `pesaFrameTable ::= { pesaMatrixMibObjects 2 }`, and `pesaFrameInvTable ::= { pesaMatrixMibObjects 3 }`. `pesaMatrix` imports `pesa` from `PESA-TC-MIB`. The fetched appendix pages do not print the `PESA-TC-MIB` assignment of `pesa`, so a full numeric serial OID is still not recorded.
- SNMP versions: SNMPv2c, compatible with SNMPv1 managers.
- Notes: The 512x512 SNMP appendix says `PESA-TC.MIB` and `PESA-MATRIX.MIB` were available from www.pesa.com and that the full MIB text is printed in the appendices. The current PESA support page lists email and phone contacts and does not host a MIB download. A 2005 IETF videomgmt message from PESA named `ftp://ftp1.pesa.com/pesa-tc.mib`, `pesa-matrix.mib`, and `pesa-audio.mib`. Those FTP files were not retrieved. GitHub code search for `PESA-TC-MIB` and `pesaFrameSerialNumber` returned no file. The Grass Valley iControl supported-device guide lists driver `SNMP — PESA SNM 35V3`, order `IC-SNMP-086`, for Cheetah, Tiger, Jaguar, Cougar, Ocelot, Bobcat, and TDM3000. That guide does not print numeric OIDs. Default communities previously recorded from the Ethernet appendix remain read `public`, write `private`, and trap `public`.
- Source: https://www.manualslib.com/manual/3573827/Pesa-Cheetah-512x512.html?page=84
- Source: https://www.manualslib.com/manual/3573827/Pesa-Cheetah-512x512.html?page=89
- Source: https://www.manualslib.com/manual/3573827/Pesa-Cheetah-512x512.html?page=91
- Source: https://ftp.nordu.net/pub/ietf/ietf-mail-archive/videomgmt/2005-09.mail
- Source: https://www.pesa.com/support

## NVISION NV9000

- PEN: 14906. IANA lists NVISION, INC., contact domain nvision1.com. IANA also lists 4559 as NVision, contact domain nvision.co.uk. Do not classify an NV9000 from PEN 4559 unless a walk returns that enterprise.
- Notes: The Grass Valley iControl supported-device guide lists `SNMP — nVision NV9000` and says the SNMP Agent option must be activated on the NV9000. The guide does not print a sysObjectID, serial OID, or MIB filename. No public NV9000 MIB was found.
- Source: https://device.report/m/0af677b649dd3a66e8e77b59169533bc9df794985ecb6a64a88fdb82715d256c.pdf
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## RFOptic RF-over-fiber systems

- PEN: 50567. IANA lists RF Optic LTD.
- Notes: RFOptic says its RF-over-fiber systems support SNMPv2c, an HTML web server, and REST. The company says it provides the MIB and traps to the customer. The monitor-and-control sheet says the system reports part numbers and serial numbers. Neither source prints numeric OIDs or a MIB filename. No public RFOptic MIB was found.
- SNMP versions: SNMPv2c, as stated on the monitor-and-control sheet.
- Source: https://rfoptic.com/rfoptic-has-launched-its-unique-snmp-html-capability-allowing-customers-to-monitor-and-manage-rfoptic-modules-and-systems-remotely/
- Source: https://rfoptic.com/Downloads/monitor-and-control/Monitor-and-Control-Software.pdf

## Phoenix Broadband ContactAgent and Site Controller

- PEN: 20433. IANA lists Phoenix Broadband Technologies, LLC.
- Notes: The ContactAgent PBT-CA-1-R manual says SNMP uses UDP ports 161 and 162 and that the default community strings are `public`. The manual names proprietary modules `pbtRootMIB` and `pbtContactAgentMIB`, plus SCTE HMS modules. It names objects `pbtCaInputTable`, `pbtCaInputText`, `pbtCaInputLowText`, `pbtCaInputHighText`, and `pbtCaOutputTable`, and does not print numeric OIDs. The manual points to `http://www.PhoenixBroadband.com/Downloads/MIBs/ContactAgent/ContactAgentMIBs.zip`. That URL and the redirected sens-usa.com path returned HTTP 404. The PowerAgent SC3 manual names `pbtRootMIB`, `pbtBatteryAgentMIB`, `pbtRemoteAgentMIB`, and `pbtEntityStatusMIB`, and points to a Site Controller MIB zip that also returned HTTP 404. A public mailing-list excerpt of `PBT-BATTERYAGENT-MIB` imports `pbtBatteryAgent` from `PBT-ROOT-MIB` and does not include the root module, so no Phoenix MIB was committed. iControl lists ContactAgent driver `IC-SNMP-056`.
- Source: https://www.sens-usa.com/hubfs/Uncontrolled%20Files/PBT%20User%20Manuals/700-000003-01-Rev-3-PBT-CA-1-R-ContactAgent-Installation-a....pdf
- Source: https://www.manualshelf.com/manual/alpha-technologies/poweragent-sc3/manual-english/page-53.html

## DTV Innovations TITAN encoders

- PEN: 48613. IANA lists DTV Innovations, LLC.
- Notes: The TITAN MPEG encoder datasheet lists SNMP for network management, web browser control, and front-panel control. It does not print numeric OIDs or a MIB filename. Do not use Ateme `TITAN-MIB` under PEN 27338 for a DTV Innovations TITAN encoder.
- Source: https://www.yumpu.com/en/document/view/31879825/titan-mpeg-video-encoder-datasheet
- Source: https://www.dtvinnovations.com/titan

## Altair IPcom and wireless intercom

- PEN: not confirmed for Equipos Europeos Electrónicos. IANA lists 3299 as Altair Data System, contact domain altair.it. That registration is not used here as the Spanish Altair intercom PEN.
- Notes: The IPX-301 and IPX-302 manuals describe NEBULA configuration software, PoE, and AoIP. The extracted manual text does not mention SNMP. The WBS-200 manual describes a wireless base station and does not mention SNMP.
- Source: https://kennell.it/wp-content/uploads/2024/07/IPX-301_manuale.pdf
- Source: https://help.altairaudio.com/images/Ipcom/Manuals/2-ENG_Manual_IPX-302.pdf
- Source: https://designservices.co.uk/files/audio/Altair_WBS-200_Base%20Station%20Manual.pdf

## Klotz Digital VADIS

- PEN: no IANA registration under the Klotz Digital name was found.
- Notes: The V 888 VADIS mainframe datasheet lists an Ethernet interface for service and control. The extracted datasheet text does not mention SNMP. No public VADIS MIB was found.
- Source: https://device.report/m/9665db939655baf29907eb93791b2be7ef58eb7400d3c076eee92651b232a167

## Bittner Audio SXL II

- PEN: no IANA registration under the Bittner Audio name was found.
- Notes: The SXL II application handbook lists event logging by email and "SNMP Syslog". The handbook does not print a MIB, a community string, or numeric OIDs. No public Bittner MIB was found.
- Source: https://www.promedias.ch/ftp/bittner-audio-applikationshandbuch.pdf

## Drake intercom and Drake Automation

- PEN: no IANA registration was found for Drake Electronics intercom. IANA lists 3263 as Drake Automation Limited, a separate broadcast automation company later sold to Columbine.
- Notes: The Clear-Com Drake CMAPSi getting-started guide describes offline map configuration for Drake 3000 and 4000 matrices. The extracted guide text does not mention SNMP. No public Drake intercom MIB was found. No public Drake Automation MIB was found.
- Source: https://clearcom.com/DownloadCenter/manuals/Drake/CMAPSi_Getting_Started-V2_1.pdf
- Source: https://www.broadcastnow.co.uk/drake-automation-sold-to-columbine/1217304.article

## Belden enterprise registrations

- PEN: 27378 Belden. 31850 Belden Solutions nv. 45776 Belden Deutschland GmbH. 51735 Shanghai Hite-Belden Network Technology Co., Ltd. 63555 Belden Inc.
- Notes: Grass Valley discovery notes already use PEN 4947. These Belden registrations are recorded so Discovery does not treat a Belden PEN as a Grass Valley sysObjectID without a walk. No public Belden AV MIB was added in this pass.
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## Remaining optical and RF registrants

- PEN: 32832 Optech Fibres Limited. 45949 RF elements s.r.o. 50894 RF Creations. 61738 DWDM.RU LLC. 5152 Cable AML, Inc. 13982 FibreSpeed Ltd. 10007 RF Innovations Pty Ltd. 4100 Wavetek Wandel Goltermann. 475 Wandel and Goltermann Technologies.
- Notes: No public MIB or numeric product OID was found for these registrants in this pass. RF Creations publishes the moreph30 analyser and the checked product page does not mention SNMP. RF Innovations Pty Ltd is a different IANA registrant from RF Industries PEN 32327.
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers
- Source: https://www.rfcreations.com/hardware-platform/moreph30
