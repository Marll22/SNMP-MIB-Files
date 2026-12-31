# Lutron, Pathway Connectivity, and Pharos

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources.

## Lutron Quantum

- PEN: 40073
- Other useful OIDs: none published in the sources checked
- Notes: The Quantum IT implementation guide documents BACnet/IP on UDP 47808 and Telnet. The port tables checked do not list SNMP. No public Lutron MIB was found. Quantum Corporation tape-library MIBs under PEN 3764 are a different company.
- Source: https://assets.lutron.com/a/documents/040423.pdf

## Pathway Connectivity Pathport

- PEN: 27222
- Notes: The PWPP RM P4 user guide documents Pathscape configuration and the Pathport, sACN, Art-Net, ShowNet, and ssACN protocols. The guide text checked does not mention SNMP. No public MIB was found.
- Source: https://img.acuitybrands.com/public-assets/catalog/1624176/pathway-pathport-pwpp-rm-p4-manual.pdf

## Pharos Controls

- PEN: no Pharos Architectural Controls entry was confirmed in the IANA file checked. PEN 14524 is Pharos Systems, which was not verified as the lighting company.
- sysObjectID: Rapid7 published scan data lists sysDescr `Pharos LPC` with sysObjectID 1.3.6.1.4.1.2021.250.255. That value is the UCD-SNMP unknown agent identifier, not a Pharos enterprise number.
- sysDescr pattern: `Pharos LPC`
- Notes: The Designer 1.4 user manual changelog lists SNMP support. Current local-network guidelines document the controller web interface on port 80 and multicast addresses 239.192.38.7 and 239.192.38.8. The Designer IO module library includes a Raritan PX module that controls outlets with SNMPv2c. That module makes the controller an SNMP client. No public Pharos controller MIB was found. Classify from sysDescr, because the observed sysObjectID is shared with other UCD-SNMP agents.
- Source: https://github.com/rapid7/recog/issues/27
- Source: https://www.etcconnect.com/WorkArea/DownloadAsset.aspx?id=10737461116
- Source: https://dl.pharoscontrols.com/documentation/application_notes/Pharos_Local_Network_Guidelines.pdf
- Source: https://www.pharoscontrols.com/support/designer/resources/io-modules/

## ServiceNow use

For Pharos LPC, classify from sysDescr `Pharos LPC`. Do not classify from sysObjectID 1.3.6.1.4.1.2021.250.255 alone, because that UCD-SNMP value is shared with other devices. Lutron and Pathway sources checked do not support an SNMP classifier.
