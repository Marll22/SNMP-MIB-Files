# Broadcast Devices, DK-Technologies, Egatel, and Mier Comunicaciones

SNMP identification notes for ServiceNow Discovery. Every fact below is taken from the cited source.

## Broadcast Devices Inc.

- PEN: 37691, Broadcast Devices Inc.
- sysObjectID: not published in the sources checked
- Model, serial, firmware, and MAC OIDs: not published in the sources checked
- SNMP versions: the RAS-200 product page says the switchers support Ethernet SNMP v2. The PAS-200 page says the switcher has an SNMP network interface.
- Notes: The downloads page lists MIB files for DPS-100D, the audio toolbox, PAS-200, and SCA-200. The direct links returned HTTP 404 from this environment. SWP-206 and SWP-200/SWP-300 MIB links point at `bdi-ny.synology.me`. No MIB file was retrieved, so no BDI module was committed.
- Source: https://broadcast-devices.com/downloads-html/
- Source: https://broadcast-devices.com/ras-200-passive-audio-switcher/
- Source: https://broadcast-devices.com/pas-200-switcher/
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## DK-Technologies

- PEN: 44159, DK-Technologies
- Notes: A public GitHub mirror of DK software and manuals did not contain an SNMP MIB. The MSD600M++ series update zip contains the DK-Matrix application, firmware images, and manuals, and no MIB. PEN 27304 is registered to DKT A/S, which is a different organization. The CATV modules already stored under `D/DKT/` belong to that other registrant.
- Source: https://github.com/KarstenHervoeHansen/dk
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## Egatel

- PEN: not found in the IANA enterprise list checked
- Notes: The MTE8000 datasheet says the control unit supports SNMP. The DataMiner TE9000 connector uses SNMP port 161 with default communities `public` and `private`. No public Egatel MIB file was found.
- Source: https://www.egatel.es/wp-content/uploads/2022/04/serie-mte8000-2022-06-28-serie-mte8000.pdf
- Source: https://docs.dataminer.services/connector/doc/Egatel_TE9000.html

## Mier Comunicaciones

- PEN: not confirmed. IANA lists Mier Communications Inc. as PEN 1224. That registration was not confirmed as the Barcelona transmitter company.
- Notes: The DataMiner 50N0176 MTDT connector uses SNMP port 161 with default communities `public` and `private`. No public Mier MIB file was found.
- Source: https://docs.dataminer.services/connector/doc/Mier_Comunicaciones_50N0176_MTDT.html
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## ServiceNow use

Do not classify these products from a private sysObjectID until a MIB or a recorded walk is available. For Egatel and Mier, the DataMiner pages only document the SNMP port and default communities.
