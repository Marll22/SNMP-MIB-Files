# TOA, Wohler, SSL, Allen & Heath, DiGiCo, Robe, Clay Paky, and disguise

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## TOA

- PEN: 2826 TOA Electronics Ltd. and 27437 TOA Corporation
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: not published in the sources checked
- SNMP versions: not published in the sources checked
- Notes: 9000M2 download pages list programming software, firmware, and an RS-232C protocol manual. No TOA MIB was found.
- Source: https://www.toaelectronics.com/en-us/downloads

## Wohler

- PEN: 61398
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: not published in the sources checked
- SNMP versions: not published in the sources checked
- Notes: A reseller page says the iAM-AUDIO-1+ supports SNMP and a web API. The official iAM-AUDIO-1 PLUS and iAM-12G-SDI manuals document a JSON API, including `GET /api/cf/presets/current`, whose example response includes `serial_number` and `model`. Those manuals do not print SNMP OIDs. Wohler software downloads list firmware, not a MIB. No Wohler MIB file was found. IANA lists Wohler Technologies Inc. at PEN 61398.
- Source: https://avacab-audiovisuales.com/en/measurement-equipment/5593-wohler-iam-audio-1-16-ch-audio-monitor
- Source: https://wohler.webwingz.co.uk/software-downloads/
- Source: https://cms.wohler.com/wp-content/uploads/iAM-AUDIO-1-PLUS_Manual.pdf
- Source: https://cms.wohler.com/wp-content/uploads/iAM-12G-SDI_Manual.pdf
- Source: https://www.iana.org/assignments/enterprise-numbers.txt

## Solid State Logic Live

- PEN: 28174. IANA assigns 28174 to Solid State Logic.
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: SSL help says the console reports connectivity network status and Dante primary and secondary network status over SNMP. System T manuals say the MIB is exported from the console GUI and that System T uses SNMPv3.
- SNMP versions: System T installation guide says System T supports SNMPv3. The Live help page describes username, authentication, and privacy fields.
- Notes: The MIB is exported from the console with Export MIB. System T release notes say later MIB files cover CPU temperature, disk usage, and per-device I/O tables. No public SSL MIB file was found. Network I/O Controller V4.4 release notes say SNMP reports PSU status, NIC status, and device name.
- Source: https://livehelp.solidstatelogic.com/Help/OptionsNetwork.html
- Source: https://manuals.plus/solid-state-logic/v4-4-network-i-o-v4-4-package-manual

## Allen & Heath, DiGiCo, Robe, Clay Paky, disguise

- PEN: not confirmed in this pass
- sysObjectID: not published in the sources checked
- Notes: Allen & Heath IT documentation lists AH-Net, discovery, HTTP, and TCP control ports, and does not list SNMP. DiGiCo support pages checked do not publish an SNMP MIB. Robe documents the REAP web portal. Clay Paky CloudIO documentation describes a web interface. disguise documents an SMC REST API for power, temperature, and fan status. No SNMP MIB was found for these products in this pass.
- Source: https://support.allen-heath.com/hc/en-gb/articles/37287399691409-Allen-Heath-for-IT-managers
- Source: https://www.robelighting.com/innovation/reap-tm-robe-ethernet-access-portal
- Source: https://help.disguise.one/hardware/smc/smc-overview

## Harmonic

- PEN: not rechecked in this note
- Notes: The repository already contains `H/Harmonic/HARMONIC-INC-NSG9000-MIB.mib`. ProStream 4000 documentation says MIB files are downloaded from the device web UI under Platform, SNMP Configuration, Download MIBs. ProView 7000 documentation says the platform has an SNMP agent. Customer portal downloads require a login. No additional public Harmonic MIB was retrieved in this pass.
- Source: https://www.yumpu.com/en/document/view/11677549/prostream-4000-user-guide-v-3300-harmonic-inc
- Source: http://affiliate.digitalglue.com/pdf/ProView7000_UserManual.pdf

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
