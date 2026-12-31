# Pixelmetrix, Verimatrix, Nevion Virtuoso, and remaining monitoring notes

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are recorded only when a checked source published them. Pull request #14 head `ab2d38f7` was current at the start of this pass. This branch does not change Nevion MIB or OID files, because pull request #14 already updates those files.

## Pixelmetrix DVStation and DVShift

- PEN: 6768. IANA lists Pixelmetrix Corporation Pte.
- The DVStation-211 product page says the unit has SNMP, VNC, and HTML controls for remote access. The DVStation-IP3 feature page lists HTML, SNMP, and CORBA remote control. The DVStation-Mini2 DVB-T specification page lists "SNMP MIB for NMS integration".
- The DVShift page says system parameters can be set and status queried from an SNMP manager or the built-in SNMP MIB.
- Direct fetches of those Pixelmetrix pages returned empty shells in this pass. The quoted sentences are from the indexed page text. No numeric OID, serial OID, community default, or public MIB file was found.
- Source: https://www.pixelmetrix.com/eng/dvstationnew.html
- Source: http://www.pixelmetrix.com/eng/fdvfeatures_dvsip.html
- Source: http://www.pixelmetrix.com/eng/dvstationminispecs%20DVB-T.htm
- Source: https://pixelmetrix.com/eng/dvshift.html

## Verimatrix VCAS

- PEN: 21247. IANA lists verimatrix.
- A publicly posted VCAS for IPTV 3.8 training document says SNMP uses UDP port 161 and that the SNMP service is `vcas_snmpd`. Platform MIBs are stored under `/opt/vcas/platform/etc/srconf/vcasmibs/` and IPTV MIBs under `/opt/vcas/iptv/etc/srconf/vcasmibs/`. Those files were not retrieved.
- The same document prints `1.3.6.1.4.1.21247` as the Verimatrix VCAS MIB identity, `1.3.6.1.4.1.21247.2.1.7` as VCIServer, `1.3.6.1.4.1.21247.2.1.7.1.1.4` as VCIServer State, and `1.3.6.1.4.1.21247.2.1.7.1.1.5` as VCIServer Version.
- A command example uses SNMPv2c and community `public` to read `1.3.6.1.4.1.21247.2.1.10.1.3.2.0`, named `vlsServerVersion.0`. The example community is from that command, not a separate factory-default statement.
- The document does not print a serial OID or a sysObjectID. The hospitality overview lists SNMP v1, v2c, and v3.
- Source: https://kupdf.net/download/vcasforiptv38_59bbd85608bbc5a109686e6d_pdf
- Source: https://wikileaks.org/sony/docs/05/docs/@Deals/Filmbank/VCAS%20for%20Hospitality%20IPTV%20-%20Overview.pdf

## Nevion Virtuoso

- PEN: 8768 and 13130. The existing Nevion row uses both numbers.
- The Virtuoso user manual revision 2.8.30 lists an SNMPv2c agent, SNMP traps on alarms, and an SNMP settings page for trap destinations, trap community, SNMPv1 or SNMPv2c, read community, and write community. The checked manual text does not print factory community defaults or numeric OIDs.
- The front-panel base view shows the product name, software version, IP address, and serial number. The maintenance page also shows the full serial number. Those are display fields, not published SNMP OIDs.
- The heartbeat trap is described as alarm id 536. That alarm id is not a numeric OID.
- Pull request #14 already updates Nevion MIB and OID files. This branch does not change those files.
- Source: https://sc-journal.com/view/1414491/nevion-virtuoso-operation-user-s-manual-262/

## Harmonic Electra XT

- PEN: 1563. IANA lists Harmonic Lightwaves. Existing Harmonic rows already use this enterprise number.
- The DataMiner Electra XT connector uses SNMP port 161. Connector defaults are get community `public` and set community `private`. Those are connector defaults, not a Harmonic factory-default statement in the connector page. The connector page does not print a serial OID or a sysObjectID.
- Do not apply the NSG9000 MIB serial notes to Electra unless a walk shows that tree.
- Source: https://docs.dataminer.services/connector/doc/Harmonic_Electra_XT.html

## Imagine Platinum SX Hybrid multiviewer

- PEN: 3142. IANA lists Leitch Technology International Incorporated. Existing Leitch rows already use this number.
- The Platinum SX Hybrid manual says the multiviewer is configured as an SNMP agent through the Windows SNMP service. The trap community example is usually `public`. That sentence is an example, not a confirmed factory default.
- The manual names MIB files `leitch.mib`, `ccsAlarm.mib`, `MULTIVIEWERMODULE.mib`, `MULTIVIEWERSYSTEM.mib`, and `PIP.mib`, and says the Leitch MIBs download from the vendor website. No public copy of those multiviewer MIB files was retrieved. The manual does not print numeric OIDs.
- The Platinum frame manual says SNMP reaches the router frame directly and that no gateway is required. Numeric router OIDs were still not printed.
- Source: https://manualzz.com/doc/32152986/imagine-communications-platinum-sx-hybrid-multiviewer-ins...
- Source: https://www.scribd.com/document/485758286/Platinum-Frame-and-System-EditionAF-20181109

## Contemporary Research

- No Contemporary Research enterprise number was found in the IANA file checked.
- The ICE-HE-DXL control notes describe RS-232, Telnet on TCP port 23, and iCC-Net UDP port 31934. The IP-DXL product page describes Ethernet display control. The checked pages do not mention SNMP.
- Do not classify Contemporary Research devices from SNMP Research PEN 99.
- Source: https://www.contemporaryresearch.com/products/ip-dxl-display-control-center/
- Source: https://ai4av.net/devices/contemporary-research/contemporary_research_ice_he_dxl_display_control_center_serial

## ServiceNow use

Classify Verimatrix VCAS only after a walk shows enterprise 21247. Use the printed VCIServer and VLS version objects for identification, and do not invent a serial OID. Do not classify Pixelmetrix, Virtuoso, Electra XT, or Platinum SX Hybrid from a sysObjectID that the checked sources did not print. Do not classify Contemporary Research from an SNMP System OID row in this catalog.
