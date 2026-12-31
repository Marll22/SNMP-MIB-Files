# Denon Professional, RCS, ENCO, and remaining audio follow-ups

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are recorded only when a checked source published them. Pull request #14 head `6de18fd1` already stores the QSC MIB and OID index, so those files were not changed.

## Denon Professional DN-500CB and DN-700R

- PEN: no IANA PEN was found under the Denon Professional name. PEN 7207 is DENON DENTAL and is not used here.
- Notes: The DN-500CB serial protocol guide documents RS-232C control. The DN-700R serial protocol guide documents RS-232C and Ethernet control with ASCII commands that start with `@` and end with carriage return. The checked DN-700R manual text does not mention SNMP. Do not classify these players from QSC enterprise 1536.
- Source: https://cdn.inmusicbrands.com/DenonPro/cdn/1672/downloads/DN-500CB_Serial_Command_Protocol_Guide_v1.4.pdf
- Source: https://cdn.inmusicbrands.com/DenonPro/cdn/1109/documents/DN-700R%20-%20Serial%20Command%20Protocol%20Guide%20-%20v1.1.pdf
- Source: https://cdn.inmusicbrands.com/DenonPro/cdn/1109/documents/DN700R_manual_ENG.pdf

## QSC DPM recheck

- PEN: the stored QSCAUDIO-MIB uses enterprise 1536. IANA lists 1531 as QSC Audio Products.
- Serial OID: the stored MIB defines `serialNumber` as `{ allProducts 1 }`, which is `1.3.6.1.4.1.1536.1.1.1`.
- Notes: The DPM help page says only SNMP version 1 is supported and that DPM Manager can export the MIB. The public DPM MIB URL serves the same QSCAUDIO-MIB already stored under `Q/QSC/`. Pull request #14 also stores that MIB and a longer QSC OID index. This branch did not change those files.
- Source: https://jp.qsys.com/resource-files/productresources/dn/dpm/q_dn_dpm_managementinformationbase.mib
- Source: http://dpmhelp.qsc.com/Content/002_Getting_Started/010_Connection_Tab.htm

## RCS Zetta

- PEN: 12090. IANA lists RCS, formerly Prophet Systems. PEN 16096 is RCS-TECHNOLOGY and is not used here.
- Notes: RCS pages checked describe a Zetta Status Feed on TCP 3132 and a Swagger API on port 3139. Those pages do not publish an SNMP MIB or numeric OID. A third-party product listing mentions SNMP monitoring. That listing was not treated as a confirmed Zetta SNMP agent.
- Source: https://www.rcsworks.com/blog/construct-advanced-workflows-through-rcs-api/
- Source: https://www.mediarealm.com.au/articles/rcs-zetta-status-feed-getting-started/
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## ENCO DAD

- PEN: 37490. IANA lists ENCO Systems, Inc.
- Notes: The 2016 DAD user manual text and the current DAD product page do not mention SNMP. Ross Video documents DAD control with the DAD Command Language over serial or Ethernet. No public ENCO MIB was found.
- Source: https://ncmhub.org/wp-content/uploads/2017/08/ENCO-DAD-Radio-Automation-Software-Manual.pdf
- Source: https://enco.com/products/dad
- Source: https://help.rossvideo.com/acuity-device/Topics/Devices/Audio-Server/ENCO.html

## Lectrosonics and Lab.gruppen recheck

- Lectrosonics DSQD programming reference documents a text request-response protocol. The checked protocol page does not mention SNMP. Source: https://lectrosonics.com/wdsupport/WebHelp/dsqd/protocol/dsqd_cmd_proto.html
- Lab.gruppen Direct Lake Messaging v3.4 documents UDP control for Lake-enabled products. The checked protocol text does not mention SNMP. Source: https://beetech-inc.com/wp/wp-content/uploads/DLM-Lake-3rd-party-protocol-v3_4.pdf

## Negative SNMP findings

- Rode RodeCaster control projects checked use USB HID or MIDI. No IANA PEN was found for Rode Microphones. Source: https://github.com/bitfocus/companion-module-requests/issues/885
- Harrison MPC5 product page checked does not mention SNMP. WTI-MPC-MIB is a Western Telematic power MIB and is not a Harrison console MIB. Source: https://harrisonaudio.com/products/mpc-5-console
- Autogram/CRL IC-10 manual text describes analog console controls and remote-start contacts. The checked manual text does not mention SNMP. Source: http://www.realoldiesradio.com/docs/Autogram1010/Autogram_IC-10_Audio_Console.pdf
- TC-Helicon VoiceLive 3 reference manual documents USB and MIDI. The checked manual text does not mention SNMP. Source: https://manualmachine.com/tchelicon/voicelive3/1803662-reference-manual/
- Benchmark DAC3 manual text checked does not mention SNMP or Ethernet. Source: https://www.bhphotovideo.com/lit_files/732206.pdf

## ServiceNow use

Do not invent OIDs for Denon Professional, RCS, ENCO, Rode, Harrison, Autogram, TC-Helicon, or Benchmark. Keep QSC DPM classification on the stored QSCAUDIO-MIB serial object after a walk confirms the device answers enterprise 1536.
