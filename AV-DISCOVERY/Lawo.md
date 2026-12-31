# Lawo

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources.

## Nova73 HD and mc2 HD core

- PEN: 14859 for Lawo AG. PEN 47720 is LAWO Informationssysteme GmbH.
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: DataMiner documents an SNMP connector for Lawo HD Core. The connector usage pages list module, router, GPIO, control port, and Dallis tables. Numeric OIDs were not printed. No public Lawo MIB file was retrieved. Lawo download center access requires registration.
- SNMP versions: not published in the sources checked
- Notes: The Nova73 HD product page says the router has an integrated web server and SNMP for system diagnosis. DataMiner connector defaults are get community `public` and set community `private`. Those are connector defaults, not confirmed Lawo factory defaults. The connector page does not print a default UDP port.
- Sources: https://docs.dataminer.services/connector/doc/Lawo_HD_Core.html ; https://lawo.com/products/nova73-hd/ ; https://docs.lawo.com/lawo-support-and-sla/lawo-support-download-software-and-components

## vSNMP

- PEN: 14859
- Notes: vSNMP is an optional VSM component that receives SNMP status from third-party devices and forwards it to vsmStudio over Ember+. The connecting page says default UDP ports are 161 for SNMP requests and 162 for traps. Read Community and Write Community can be changed. The fetched connecting page does not print default community names. The trap page recommends multicast destination `224.161.22.1` on port 162. The installation page says UDP 161 and 162 must be allowed, plus TCP and UDP ports 12200 to 12211. The MIB page says the product includes a standard library of about 300 MIB modules. These pages do not say that a Lawo console answers SNMP.
- Sources: https://docs.lawo.com/vsm-ip-broadcast-control-system/vsnmp-user-manual/vsnmp-introduction ; https://docs.lawo.com/vsm-ip-broadcast-control-system/vsnmp-user-manual/vsnmp-connecting-to-a-device ; https://docs.lawo.com/vsm-ip-broadcast-control-system/vsnmp-user-manual/vsnmp-working-with-device-classes ; https://docs.lawo.com/vsm-ip-broadcast-control-system/vsnmp-user-manual/vsnmp-installation ; https://docs.lawo.com/vsm-ip-broadcast-control-system/vsnmp-user-manual/vsnmp-managing-mib-files

## ServiceNow use

Confirm SNMP on the device before adding a classifier. Do not invent Lawo OIDs. Do not classify a Lawo console from the vSNMP manager notes.

## Power Core and ruby

- PEN: 14859
- Notes: The Power Core User Manual V8.0.0 describes CAN connection of a ruby surface and Ember+ control. The extracted manual text does not mention SNMP. The DataMiner Power Core connector uses Ember+ on default port 9000.
- Source: https://docs.lawo.com/files/100213203/115779348/1/1722251712000/Power+Core+User+Manual+V8.0.0_1.pdf
- Source: https://docs.dataminer.services/connector/doc/Lawo_Power_Core.html

## mc256

- PEN: 14859
- Notes: The mc256 product overview lists Ember+, RTP-MIDI, and OASIS for external control. The fetched overview and the mc256 MKIII installation guide extracted text do not mention SNMP.
- Source: https://docs.lawo.com/audio-production-mc-mixing-consoles/mc56/mc56-product-overview
