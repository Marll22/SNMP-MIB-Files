# SkyStream SMR, iPlex, nCompass, and Wohler vMON follow-ups

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are recorded only when a checked source published them. Pull request #14 head `b7e07403` was current before this commit. That branch does not change SkyStream, Tandberg, or Wohler files. MediaPlex-20 notes were already on the remote branch in `c9312c4e`.

## SkyStream SMR-24, SMR-25, and SMR-26

- PEN: 3511. IANA lists SkyStream, Inc. The SMR user guide prints the MIB path private, enterprises, skyStream, skyStreamMgmt, skyStreamDbn, skyStreamDbnMibObjects. The guide does not print the numeric index of `skyStreamDbn`, so a full numeric product OID was not recorded.
- Notes: The SMR-24, SMR-25, and SMR-26 version 4.3.1 user guide says the agent supports SNMPv1/v2c or SNMPv3, plus MIB-II and an enterprise MIB. The guide says the default community string is `public`. When SNMPv1/v2c is applied, the guide says the agent sets the read community to `public` and leaves the read/write community uninitialized, so SNMP SET requests are rejected until a read/write community is configured. Trap security name defaults to `public` for SNMPv1/v2c. The installation CD lists eleven MIB files: `skystream-root-mib`, `skystream-tc-mib`, `skystream-products-mib`, `skystream-forwarding-mib`, `skystream-interfaces-mib`, `skystream-content-mib`, `skystream-notification-mib`, `skystream-redundancy-mib`, `skystream-status.mib`, `skystream-swinfo-mib`, and `skystream-macforwarding-mib`. No public copy of those MIB files was retrieved.
- SNMP versions: SNMPv1/v2c or SNMPv3, as printed in the guide.
- Source: https://cdn3.guidessimo.com/view/1335/1335378-smr24.pdf
- Source: https://www.manualslib.com/manual/1288112/Skystream-Networks-Smr-24.html
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## SkyStream iPlex

- PEN: not printed in the iPlex CLI reference checked. iControl describes iPlex as formerly SkyStream iPlex. Do not classify an iPlex from PEN 3511 until a walk returns that enterprise.
- Notes: The iPlex version 5.0 CLI reference documents `snmp-server` settings for read community, read/write community, location, contact, trap community, trap destination, and SNMPv3 users. A sample configuration prints `snmpReadCommunity "public"`, `snmpReadWriteCommunity "private"`, and `snmpTrapCommunity "private"`. The guide does not label those sample values as factory defaults. The CLI example types `snmpReadCommunity public`. No MIB filename, sysObjectID, or numeric OID was printed in the checked CLI pages. Grass Valley iControl lists plug-in `SNMP — Ericsson/Tandberg iPlex`, order `IC-SNMP-172`.
- Source: https://www.scribd.com/document/172666227/iPlex-Version-5-0-CLI-Reference
- Source: https://www.manualsdir.com/manuals/795982/grass-valley-icontrol-supported-devices-v1.html?page=19

## Tandberg nCompass

- PEN: not printed in the pages checked. Do not classify nCompass from Cisco/Tandberg codec PEN 5596.
- Notes: The DataMiner nCompass connector uses SNMP and serial communication. Connector defaults are SNMP port 161, get community `public`, and set community `private`. Those are connector defaults. The serial connection uses port 80 by default. The connector polls Server 1 State and Server 2 State and displays device and alarm tables. The connector page does not print numeric OIDs or a MIB filename. Grass Valley iControl lists plug-in `SNMP — Ericsson/Tandberg nCompass`, order `IC-SNMP-081`.
- Source: https://docs.dataminer.services/connector/doc/Tandberg_nCompass.html
- Source: https://manualzz.com/doc/65925732/grass-valley-icontrol-reference-guide

## Wohler vMON

- PEN: 61398. IANA lists Wohler Technologies Inc.
- Notes: The vMON-170-8K series user guide and the vMON-240-4K+ user guide document TSL UMD, LAN color correction, and firmware upgrade. The checked guide text does not mention SNMP. No vMON MIB or numeric OID was found.
- Source: https://cms.wohler.com/wp-content/uploads/vMON-170-8K_Manual.pdf
- Source: https://cms.wohler.com/wp-content/uploads/vMON-240-4K-PLUS_Manual.pdf

## ServiceNow use

Classify a SkyStream SMR from PEN 3511 together with a walk under `skyStreamDbn` after the live index is confirmed. Use read community `public` only as the SMR default printed in the guide. Do not classify iPlex, nCompass, or Wohler vMON from a sysObjectID that the checked sources did not print.
