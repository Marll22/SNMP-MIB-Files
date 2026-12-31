# Ultrix, Selenio MCP, Nagra, Lawo vSNMP, and remaining router and timing notes

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are recorded only when a checked source published them. Pull request #14 head `ab2d38f7` was current at the start of this pass. This branch does not change Ross or Harris MIB and OID files, because pull request #14 already updates those files.

## Ross Ultrix

- PEN: 27399. IANA lists Ross Video Limited.
- The Ultrix user guide revision 14 says SNMP requires the Ultricore-SNMP license. The agent uses SNMP version 2. The default SNMP community name is `ultricore`.
- The guide names the `ULTRIX-NODE` MIB and the reference objects `ultrixNodeAlarmsRefAStatus`, `ultrixNodeAlarmsRefBStatus`, `ultrixNodeAlarmsRefAStatusEvent`, and `ultrixNodeAlarmsRefBStatusEvent`. It does not print the numeric OIDs for those objects.
- On ULTRIX-FR1 and ULTRIX-FR2, the single physical REF A input is reported by the REF B objects. The guide says not to use the REF A objects on those frames.
- The frame serial number is shown on the DashBoard Product Info page. The guide does not print a serial OID.
- The Ultrix MIB download page requires a Ross login. Public copies were not retrieved. Pull request #14 already updates Ross MIB and OID files, so this branch does not add Ultrix MIB files.
- The existing Ross row already records community `ultricore` and the openGear serial OIDs. Do not classify an Ultrix frame from the openGear serial OIDs.
- Source: https://documentation.rossvideo.com/files/Manuals/Routers/Ultrix/User%20Guides/Ultrix%20User%20Guide%20(2101DR-004).pdf
- Source: https://www.rossvideo.com/support/software-downloads/ultrix-snmp-mibs/

## Imagine Selenio MCP1

- PEN: 290 is the Harris / L3Harris enterprise already used by the Selenio ENC1 row. PEN 29286 is Imagine Communications, already used by the Nexio row.
- The MCP1 manual says MIB files download from the frame. `InfrastructureNetwork.mib` is at `http://<controller>/InfrastructureNetwork.mib`. A module MIB is at `http://<controller>/mib/slot<slot#>/snmp.mib`. Slot 0 is the controller.
- The default frame IP address is `192.168.100.250`. The default web user is `Administrator` with a blank password.
- The SNMP agent page lists SNMPv2 or SNMPv3. The community string is one value used for both read and write. The checked manual text does not print a factory community default. The DataMiner MCP3 connector default community is `public` for get and set. That is a connector default.
- The repository already stores Harris infrastructure MIB files. Pull request #14 updates Harris MIB and OID files, so this branch does not change those files.
- Source: https://manualzz.com/doc/31755659/imagine-communications-selenio-mcp1-media-convergence-pla...
- Source: https://docs.dataminer.services/connector/doc/Imagine_Communications_Selenio_MCP3.html

## Kudelski Nagra Merlin

- PEN: 1722. IANA lists Kudelski SA. The registered contact email uses the nagra-kudelski.ch domain.
- The DataMiner Nagra Merlin connector uses SNMP port 161. Connector defaults are get community `public` and set community `private`. Those are connector defaults. The connector page does not print a serial OID, a sysObjectID, or a MIB filename.
- Do not classify Nagra Merlin from the DVB Simulcrypt SIM-MIB under enterprise 2696 unless a Nagra source says that agent is present.
- Source: https://docs.dataminer.services/connector/doc/Nagra_Merlin.html

## Lawo vSNMP

- PEN: 14859. IANA lists Lawo AG. IANA 47720 is LAWO Informationssysteme GmbH, a different organization.
- The vSNMP introduction says vSNMP is an optional VSM component that receives SNMP v1 and v2 status from third-party devices and forwards it to vsmStudio over Ember+. The recommended mode is traps. The page describes vSNMP as a manager of other devices. It does not say that a Lawo console answers SNMP, and it does not print a Lawo sysObjectID.
- Source: https://docs.lawo.com/vsm-ip-broadcast-control-system/vsnmp-user-manual/vsnmp-introduction

## Evertz 5700MSC, EVS DYVI, and Softvelum Nimble Streamer

- Evertz PEN: 6827. The DataMiner 5700MSC technical page says the connector uses SNMP on port 161. It does not print a community default, a serial OID, or a sysObjectID. Do not invent an ENTITY-MIB serial for this clock.
- EVS PEN: 5353. The Cerebrum protocol list names EVS DYVI PixTally and Ember+ for the DYVI switcher. The checked list does not name SNMP for DYVI. Do not classify a DYVI switcher from the XT server SNMP notes.
- Softvelum: no Softvelum enterprise number was found. Nimble Streamer monitoring uses the HTTP API on port 8082 and `/manage/server_status`. IANA 37447 is Nimble Storage, and 6202 is Nimble, Inc. Those are different organizations. Do not classify Nimble Streamer from the Nimble Storage MIB.
- Source: https://docs.dataminer.services/connector/doc/Evertz_5700MSC_Technical.html
- Source: https://evs.com/sites/default/files/2021-05/Cerebrum%20protocol%20list%20V2.01%20%28May21%29.pdf
- Source: https://blog.wmspanel.com/2021/06/zabbix-monitoring-nimble-streamer-srt.html

## ServiceNow use

Classify an Ultrix router only after the Ultricore-SNMP license is present and a walk shows the Ultrix tree. Use community `ultricore` only as the documented default, and do not reuse the openGear serial OIDs. Download Selenio MCP MIBs from the frame before building a pattern. Do not classify Lawo vSNMP, DYVI, or Nimble Streamer from an SNMP System OID row in this catalog.
