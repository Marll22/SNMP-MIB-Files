# dbSpectra, RYMSA, Telewave, Coaxial Dynamics, TX RX, and Comprod follow-ups

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are recorded only when a checked source published them. Pull request #14 head `43e0da22` had no files for these manufacturers.

## dbSpectra DSXPM and older DSPM

- PEN: 42066. IANA lists dbSpectra. IANA also lists 32762 as AKSolutions, with the same contact name as the dbSpectra registration.
- Model OID: the DSXPM manual prints MIB tree `dbSpectra(42066)`, `dbSpectraInfo(1)`, `smartproducts(10)`, `dbsDSPM(200)`, `dbsDSPmMibObjects(1)`, `dbsDSPmSysInfo(1)`, and `dbsDSPmSysInfoName(1)`.
- Serial OID: the same tree prints `dbsDSPmSysInfoSerial(2)`. The numeric form of that printed tree is `1.3.6.1.4.1.42066.1.10.200.1.1.2`.
- Firmware OID: the tree prints `dbsDSPmSysInfoFWVer(3)`, which is `1.3.6.1.4.1.42066.1.10.200.1.1.3`.
- Other useful OIDs: the older DSPM manual prints forward power `1.3.6.1.4.1.32762.3.1`, alarms `.3.6`, warnings `.3.7`, site number `.2.3`, and trap integers for forward power `.3.11`, reflected power `.3.12`, VSWR `.3.13`, temperature `.3.14`, and volts `.3.15`.
- SNMP versions: the DSXPM manual lists SNMPv2c and SNMPv3. The older DSPM manual lists an SNMPv2c agent.
- Notes: The DSXPM manual says MIB files download from the SNMP setup page and that two MIB files are required. Those device downloads were not retrieved. The older DSPM manual points to `http://www.dbspectra.com/resources/DSPM.zip`. That zip contains `DSPM.mib`, whose module text is an AKSolutions MIB under enterprise 32762 and whose product example is AK883XAIS. `smilint -l 3` reported syntax errors, and mibdump failed, so the file was not committed. Do not treat a walk of enterprise 32762 as a current DSXPM serial without checking the firmware generation. The newer DSXPM tree uses enterprise 42066.
- Source: https://www.dbspectra.com/wp-content/uploads/resources/Manual_/DSXPM_User_Manual/DSXPM_User_Manual.pdf
- Source: http://www.dbspectra.com/instructions/095623-000.B_DSPM.pdf
- Source: https://www.dbspectra.com/resources/DSPM.zip
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## dbSpectra DSCHPM

- PEN: 42066 is the dbSpectra registration. The DSCHPM manual excerpt checked prints `dbsDCHPM(250)` and says `dchpmSysInfo` includes the serial number and firmware version. That excerpt does not print the enterprise prefix, so a full numeric serial OID was not recorded.
- SNMP versions: the manual lists SNMP V2c and V3.
- Notes: The manual names `DBSPECTRAINC-MIB` as the common module and `DBS-CHPM-MIB` as the product module. It says both download from the unit SNMP setup page. Public copies of those files were not found. Guessed download URLs on dbspectra.com returned HTTP 404.
- Source: https://www.dbspectra.com/wp-content/uploads/resources/Manual_/DSCHPM_User_Manual/DSCHPM_User_Manual.pdf

## RYMSA site control unit

- PEN: no IANA registration under the RYMSA name was found.
- Notes: The RYMSA 2010 base-station antenna catalogue lists SNMP among the protocols of the Site Control Unit used with remote antenna control units and tower-mounted amplifiers. The catalogue does not print numeric OIDs or a MIB filename. No public RYMSA MIB was found.
- Source: https://cosconor.fr/GSM/Divers/Equipment/Others/Rymsa/Catalogue%202010.pdf

## Telewave wattmeters and alarm panels

- PEN: no IANA registration under the Telewave name was found.
- Notes: The checked Telewave catalog text and the PM5C1S alarm-panel manual describe wattmeters, relay contacts, and meters. Those extracted texts do not mention SNMP. A 2019 Telewave note describes cloud monitoring for later IoT sensors and does not print SNMP OIDs.
- Source: https://www.telewave.com/wp-content/uploads/2016/06/Telewave_Catalog_31.pdf
- Source: https://www.telewave.com/wp-content/uploads/2024/11/Technical-Manual-Model-PM5C1S-241112.pdf

## Coaxial Dynamics Web Wattchman

- PEN: no IANA registration under the Coaxial Dynamics name was found.
- Notes: The Model 81096 manual describes Ethernet web access, RS-232 setup, and relay contacts. The extracted manual text does not mention SNMP.
- Source: https://www.coaxial.com/manuals/81096.pdf

## TX RX Systems tower-top amplifiers

- PEN: 54233. IANA lists TX RX Systems.
- Notes: The TTA System 440 manual documents SNMPv1 and SNMPv3 trap collectors and says TXRX MIB files download from the SNMPv3 traps page. The fetched manual page says the TXRX Enterprise OID is a factory-loaded value and does not print the number. The older 434B manual says Bird Technologies supplies the MIB as a downloadable file. Bird support says MIB requests need the model number. No public TX RX MIB file was retrieved. Do not classify a TX RX unit from Bird PEN 21581 unless a walk returns that enterprise.
- SNMP versions: SNMPv1 and SNMPv3 are documented on the TTA 440 manual pages checked.
- Source: https://www.manualslib.com/manual/3695827/Tx-Rx-Systems-Tta-System-440-Series.html?page=53
- Source: https://www.manualslib.com/manual/2924159/Tx-Rx-Systems-434b-83h-01-T.html?page=36
- Source: https://birdrf.zendesk.com/hc/en-us/articles/4412899987479-How-do-I-get-the-MIB-file-for-my-Bird-product

## Comprod

- PEN: 54488. IANA lists Comprod Inc. PEN 31561 is Telecomproduct and is not used here.
- Notes: No public Comprod MIB or numeric product OID was found in this pass.
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers
