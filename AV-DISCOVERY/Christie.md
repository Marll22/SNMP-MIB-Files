# Christie

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## Cinema and projector families matching sysObjectID prefix 1.3.6.1.4.1.25766

- PEN: 25766
- sysObjectID: prefix 1.3.6.1.4.1.25766
- sysDescr pattern: not published in the sources checked
- Model OID: 1.3.6.1.4.1.25766.1.12.1.1.2.1.0
- Serial OID: 1.3.6.1.4.1.25766.1.12.1.1.2.4.0
- Firmware OID: 1.3.6.1.4.1.25766.1.12.1.1.2.7.0
- MAC OID: not published in the sources checked
- Other useful OIDs: Lamp hours 1.3.6.1.4.1.25766.1.12.1.1.3.5.1.6.1. LibreNMS snmprec for a Solaria unit shows sysDescr Solaria and sysObjectID 1.3.6.1.4.1.25766.1.12.1.4.
- SNMP versions: SNMPv2 and SNMPv3 are documented on cinema manuals.
- Notes: Christie MIBs are downloaded from the projector and are not published for redistribution. The M Series user guide hosts MIB files at `//hostname/mibs/`. CP2308 and CP23xx cinema manuals download the MIB from Service Setup, Network Settings, SNMP, Download MIB. Some Christie-branded installation projectors such as LHD720i were manufactured by Hitachi and may answer with net-snmp sysObjectID 1.3.6.1.4.1.8072.3.2.10.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/christie-projector.yaml
- Source: https://www.christiedigital.com/globalassets/resources/public/020-102535-03-christie-lit-man-usr-cp2308.pdf
- Source: https://www.manualsdir.com/manuals/853773/christie-m-series-wu14k-m-wuxga-3dlp-projector-no-lens.html?page=56

## Velvet E500 LED controller

- PEN: 25766
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: `1.3.6.1.4.1.25766.1.13.30.1.1.6` (`cdSerialNumber`)
- Firmware OID: `1.3.6.1.4.1.25766.1.13.30.1.1.7` (`cdFirmwareVersion`)
- MAC OID: not published in the sources checked
- Other useful OIDs: temperature `1.3.6.1.4.1.25766.1.13.30.1.1.4`. The E500 user guide lists traps including `cdTemperatureWarning`, `cdVoltageWarning`, `cdRXcardsConnected`, and port connect traps.
- SNMP versions: not published in the sources checked
- Notes: Christie publishes `christie-velvet-led-display-system-mib-files.zip`. The zip contains `CDS-SMI.MIB` and a file named `CDS-E500.MIB` whose module name is `CDS-NOVA`. Those MIB files are tracked in pull request #14 and were not copied onto this branch. The vendor `CDS-NOVA` text uses ideographic spaces and enumeration names that contain spaces. Identity OIDs from that public zip are indexed in `OID/C/Christie Digital/OIDS.csv`.
- Source: https://www.christiedigital.com/globalassets/resources/public/christie-velvet-led-display-system-mib-files.zip
- Source: https://www.christiedigital.com/globalassets/resources/public/020-102222-02-christie-lit-man-usr-velvet-e500.pdf

## Vive Audio CDA amplifiers and SKA-3D

- PEN: 25766
- Notes: CDA2/CDA3 and CDA5/CDA7.5 manuals describe analog amplifiers. The fetched text does not mention Ethernet or SNMP. The SKA-3D manual documents RS-232 at 115200 baud, HTTP port 80, and Telnet port 23, with default IP `192.168.206.100`. The fetched SKA-3D manual text does not mention SNMP. Do not classify SKA-3D from Christie projector SNMP OIDs.
- Source: https://www.christiedigital.com/globalassets/resources/public/020-100355-02-christie-lit-man-usr-vive-cda2-cda3.pdf
- Source: https://www.christiedigital.com/globalassets/resources/public/020-101056-02-christie-lit-man-usr-vive-ska-3d.pdf

## LW555, LX505/LX605, and L2K1000 community defaults

- PEN: 25766
- Notes: The LW555, LX505/LX605, and L2K1000 network manuals say SNMP access is read-only and that the default community name is `public`. Trap community default is also `public`. Up to 10 trap addresses can be registered. PJ Network Manager says the default community is `public`.
- Source: https://www.christiedigital.com/globalassets/resources/public/020-000251-christie-lw555-user-manual-network-set-up.pdf

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.

## H Series, GS 555 and GS 630, TruLife+, Roadie 4K, D4K-60, Mirage 4K, and Jazz Series

- PEN: 25766
- Notes: H Series manual 020-000772-02, GS 630/635 manual 020-001213-02, and GS 555 manual 020-000724-03 say SNMP Read Community default is `private`. TruLife+ serial reference 020-103316-13 says `SNM+READ` default name is `private`. Roadie 4K, D4K-60, and Mirage 4K serial references say `SNM+READ` default password is `private`. Jazz Series user manual 020-002122-03 describes SNMP Read Community as a plain-text password and does not print a default. Do not use the LW555 or DHD800 `public` default for the H Series or GS Series models listed here.
- Source: https://www.christiedigital.com/globalassets/resources/public/020-000772-02-christie-lit-man-usr-h-series.pdf
- Source: https://www.christiedigital.com/globalassets/resources/public/020-001213-02-christie-lit-man-usr-gs-630-635.pdf
- Source: https://www.christiedigital.com/globalassets/resources/public/020-000724-03-christie-lit-man-usr-gs-series.pdf
- Source: https://www.christiedigital.com/globalassets/resources/public/020-103316-13-Christie-LIT-TECH-REF-TruLifePlus-API.pdf
