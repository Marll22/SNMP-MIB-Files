# Ayecka, SVM Microwaves, Cabletime, Shiron, and Aztec Radiomedia

SNMP identification notes for ServiceNow Discovery. Every OID below is taken from the cited source.

## Ayecka SR1

- PEN: 27928, Ayecka Communication Systems Ltd.
- Serial OID: `serialNumber` `1.3.6.1.4.1.27928.101.3.3`
- Firmware OID: `softwareVersion` `1.3.6.1.4.1.27928.101.3.5`. `fpgaVersion` is `1.3.6.1.4.1.27928.101.3.6`.
- MAC OID: `managementMacAddress` `1.3.6.1.4.1.27928.101.2.3`
- Other useful OIDs: `hardwareVersion` `1.3.6.1.4.1.27928.101.3.7`
- Notes: EUMETSAT publishes `SR1c_v1.05b255.mib`. The module name is `SR1`. It failed `smilint -l 3` because identifiers contain underscores and `MODULE-IDENTITY` has no revision. The file was not committed. Identity assignments were resolved from the published `::=` clauses.
- Source: https://sftp.eumetsat.int/public/folder/uscvknvooksycdgpmimjnq/User-Materials/EUMETCast_Support/EUMETCast_Licence_cd/Linux/DVB_devices/SR1/SR1_updates/SR1c_v1.05b255.mib

## SVM Microwaves

- PEN: 4462, SVM Microwaves, s.r.o.
- Model OID: modem type column `mrpModemZariz` `1.3.6.1.4.1.4462.1.1.2.1.5`
- Firmware OID: `mrpVerze` `1.3.6.1.4.1.4462.1.1.4`
- Other useful OIDs: `mrpNazev` `1.3.6.1.4.1.4462.1.1.3`
- Notes: The ZEUS page prints the ASN.1 MIB for SARS 11 and SDM 10 modems. The printed module is not valid SMIv1 or SMIv2. It was not committed.
- Source: http://www.svm.cz/swzeusinf.php?SW=

## Cabletime

- PEN: 5838, Cabletime Ltd
- Notes: The MediaStar 778 brochure lists SNMP and says the MIB is available on request. The 782-DS quick start says MIB files are available on request. No public Cabletime MIB was found.
- Source: http://files.d-tools.com/Visualizations/Approved/Cabletime/Documents/Cabletime_Brochure17.pdf
- Source: https://www.manualslib.com/manual/2008887/Mediastar-782-Ds.html?page=4

## Shiron

- PEN: 3806 and 12775
- Notes: The InterSKY technical overview says monitor and control is SNMP-based via the LAN interface. No public MIB or numeric OID was found.
- Source: https://www.satellite-bandwidth.net/NewEra-2015/equipment-manuals/Shiron%20InterSky/TechSpec_InterSKY.pdf

## Aztec Radiomedia

- PEN: 4651, Aztec Radiomedia
- SNMP versions: the IP2 manual says the agent is SNMP v1 and MIB-II.
- Notes: The manual prints `aztec OBJECT IDENTIFIER ::= { enterprises 4651 }` and the generic trap `IP2_TRAP`. It says `IP2_MIB.MIB` is available on request. Numeric object OIDs were not printed. Later Audemat-Aztec manuals say the MIB downloads from the device web page.
- Source: https://manualzilla.com/doc/5739740/aztec-radiomedia-sa-electronics-acting-via-networks

## ServiceNow use

For Ayecka SR1, use `serialNumber`, `softwareVersion`, and `managementMacAddress` after confirming the device answers under `1.3.6.1.4.1.27928.101`. Do not invent serial OIDs for Cabletime, Shiron, or Aztec.
