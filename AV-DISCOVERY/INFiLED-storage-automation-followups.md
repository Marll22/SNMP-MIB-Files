# INFiLED, storage, and remaining automation follow-ups

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are recorded only when a checked source published them. Pull request #14 head `aa279abc` was current during this pass. This branch does not change PR #14 OID files.

## INFiLED, LianTronics, AOTO, and SNA Displays

- INFiLED: the APAC support page lists project support contacts and does not publish an INFiLED MIB. No INFiLED enterprise number was found in the IANA list used by this repository. LED walls from this class of vendor are often driven by a sending-card vendor. NovaStar COEX SNMP facts remain under the NovaStar identification rows, including controller model `1.3.6.1.4.1.319.10.10.1.2` and firmware `1.3.6.1.4.1.319.10.10.1.3`. Do not classify an INFiLED panel from NovaStar OIDs unless a walk shows that tree.
- LianTronics: the FC series manual names NovaLCT-Mars control software. The resource hub lists brochures and does not publish a LianTronics MIB. No LianTronics enterprise number was found.
- AOTO: IANA lists 52822 as Shenzhen AOTO Electronics Co., Ltd. A DataMiner question about the ATLVC-8K controller says the vendor documentation does not publish a VendorOID. No public AOTO MIB or numeric product OID was found. Do not classify an AOTO controller from PEN 52822 unless a walk returns that tree.
- SNA Displays: the FAQ describes QUASAR diagnostics and calibration and does not mention SNMP. The SNA Displays app and Nebula portal describe live wall status, cabinet health, and network-device monitoring. No SNA Displays MIB or enterprise number was found.
- Source: https://infiled.asia/support/
- Source: https://www.liantronics.com/resource.html
- Source: https://community.dataminer.services/question/vendoroid-for-aoto-atlvc-8k-video-controller/
- Source: https://snadisplays.com/faqs/
- Source: https://coex.wiki/en/Intro&Info/SNMP

## EditShare, Facilis, GB Labs, and Square Box CatDV

- EditShare: the Guardian data sheet says SNMP for an EditShare cluster can be enabled and configured in EFS Control. The EFS Ultimate Field page says daily health reports include SNMP alerts for drive health and space utilization. The firewall note lists SNMP among administrator ports. No EditShare enterprise number was found in the IANA list used by this repository. Search summaries that named 26362 or 12172 are incorrect: IANA lists 26362 as Wenzel Elektronik GmbH and 12172 as Transparent Systems. No public EditShare MIB or numeric OID was found.
- Facilis TerraBlock: the setup manual describes TerraBlock Manager, SMDriveMonitor, and CommandApp. The extracted manual text does not mention SNMP or publish a MIB. No Facilis enterprise number was found.
- GB Labs: the CoreONE page lists SNMP among monitoring features for FastNAS, UltraNAS, EchoNAS, and NebulaNAS. The page does not publish a MIB, community, or numeric OID. No GB Labs enterprise number was found.
- Square Box CatDV: the server manual describes a web System Monitoring dashboard. The Worker Node manual describes a REST API for worker status. The checked pages do not mention SNMP. No Square Box enterprise number was found.
- Source: https://editshare.com/wp-content/uploads/2024/06/ds-Guardian.pdf
- Source: https://editshare.com/products/efs-storage/efs-ultimate-field/
- Source: https://www.manualslib.com/manual/1398657/Facilis-Terrablock.html
- Source: https://www.gblabs.com/core-one
- Source: https://docs.squarebox.com/catdv-server/catdv-server-manual/System-Monitoring.html

## Sundance Digital and Aveco ASTRA

- Sundance Digital: IANA lists 22965 as Sundance Digital, Inc. A 2005 TV Tech note says Titan remote capabilities were demonstrated with SNMP and that SNMP monitoring tracked hardware subsystems and digital signals. The FastBreak NXT manual describes ListProcessor and SIDON control over TCP/IP, RS-422, and GPI, and the extracted text does not print a MIB or numeric OID. No public Sundance MIB was found. Do not classify a Sundance automation host from PEN 22965 unless a walk returns that tree.
- Aveco: IANA lists 33858 as Aveco s.r.o. The download center lists a technical reference sheet titled ASTRA integration with external monitoring systems via SNMP. The download center and `/en/download/` paths returned HTTP 401 in this pass, so that sheet was not retrieved. The external database sheet says an external monitoring system can track malfunctions via SNMP. The Harmonic Spectrum XE sheet says ASTRA continually monitors Spectrum XE status. Neither retrieved sheet prints an Aveco numeric OID. GitHub code search for `1.3.6.1.4.1.33858` returned no file.
- Source: https://www.tvtechnology.com/equipment/sundance-digital-to-roll-out-fastbreak-version-4
- Source: https://resources.avid.com/SupportFiles/attach/Sundance/FBNXT_Manual_20061228.pdf
- Source: https://www.aveco.com/en/document-download-center
- Source: https://www.aveco.com/files/media/0/l59yn/astra-harmonic-spectrumxe-integration-trs-1016-00.pdf

## Pebble Beach enrichment

- The existing Pebble Beach Systems row already records PEN 37104 and the DataMiner note that SNMP on port 161 was used before connector version 2.1.0.x. The same catalog page prints default get community `public` and set community `private`, and says SNMP support was removed in later firmware. The Marina data sheet says alerts can be sent into SNMP-based systems. No public Pebble MIB or numeric OID was found.
- Source: https://catalog.dataminer.services/details/4e981957-aad5-4312-b956-54302a9e8745
- Source: https://www.pebble.tv/wp-content/uploads/2014/06/PBS-Marina-Data-Sheet-1.pdf

## ServiceNow use

Do not add SNMP System OID rows for INFiLED, LianTronics, AOTO, SNA Displays, Facilis, Square Box, or Sundance Digital from this catalog. For EditShare and GB Labs, classify only after a walk of the installed agent returns a sysObjectID. For a NovaStar-driven LED wall, use the NovaStar identification rows only after the walk shows enterprise 319. For Pebble Beach EMS, expect SNMP only on firmware that still exposes the older agent, and confirm the live community.
