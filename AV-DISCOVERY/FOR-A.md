# FOR-A

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources.

## TGR-2200

- PEN: 20175
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: tgr2200ProductName 1.3.6.1.4.1.20175.1.364.1.1
- Serial OID: tgr2200SerialNumber 1.3.6.1.4.1.20175.1.364.1.3
- Firmware OID: tgr2200SoftwareVersion 1.3.6.1.4.1.20175.1.364.1.5
- MAC OID: not published in the sources checked
- Other useful OIDs: power 1 status .1.101, power 2 status .1.102, alarm LED .1.103, reference input .1.104, NTP status .1.107.
- SNMP versions: not stated in the MIB file
- Notes: The official MIB text was downloaded from https://www.for-a.co.jp/download_file.php?id=3282&product_id=4919. The module passed smilint level 3, compiled with pysmi, and snmptranslate resolved tgr2200SerialNumber. It is stored as `F/FOR-A/FORA-TGR2200-MIB.mib`. The file carries a FOR-A copyright notice and no separate redistribution prohibition was found in the file.
- Source: https://www.for-a.co.jp/product-resources/downloads/

## MFR routers

- PEN: 20175
- Model OID: remote-unit model column mfrRuModelName 1.3.6.1.4.1.20175.1.304.8.1.3
- Firmware OID: mfrMuCpu1FirmVer 1.3.6.1.4.1.20175.1.304.3.7
- MAC OID: mfrMuCpu1Mac 1.3.6.1.4.1.20175.1.304.3.6
- Other useful OIDs: power, fan, CPU, matrix, and slot alarms under 1.3.6.1.4.1.20175.1.304. Traps under .304.10.
- SNMP versions: SNMPv2C stated in the MFR web-control manual
- Notes: The MFR Series MIB file on the FOR-A download page requires login and was not retrieved. OIDs above are printed in the public web-control manual.
- Source: https://www.for-a.com/assets/mfr4000/items/MFR4000_6000_Web_Control-E-V1_04_SC.pdf

## FA-9600

- PEN: 20175
- Model OID: fa9600ProductName 1.3.6.1.4.1.20175.1.338.1.1.1
- Serial OID: fa9600SerialNumber 1.3.6.1.4.1.20175.1.338.1.1.4
- Firmware OID: fa9600Firmware1Version 1.3.6.1.4.1.20175.1.338.1.1.10
- Other useful OIDs: fan status .1.2.1.1 through .1.2.1.3, power status .1.2.1.11 and .1.2.1.12, FPGA temperature .1.2.1.21 and .1.2.1.22, input video status under .1.2.2.1.
- SNMP versions: SNMPv2c stated in the FA-9600 manual excerpt
- Notes: The manual says the MIB is included on the supplied CD-ROM. The vendor MIB download requires login and was not retrieved. Read communities and trap destinations are configured on the SNMP system settings page.
- Source: https://www.easymanua.ls/for-a/fa-9600-series/manual?p=185
- Source: https://www.easymanua.ls/for-a/fa-9600-series/manual?p=169

## FA-9500

- PEN: 20175
- Model OID: fa95ProductName 1.3.6.1.4.1.20175.1.301.1.1
- Serial OID: fa95SerialNumber 1.3.6.1.4.1.20175.1.301.1.4
- Firmware OID: fa95SoftVersion 1.3.6.1.4.1.20175.1.301.1.11
- Other useful OIDs: fa95UnitName 1.3.6.1.4.1.20175.1.301.1.3; FPGA versions .1.12 through .1.14; software options under .1.100; slot A and slot B under .1.200.1 and .1.200.2; video process under .2.1; input select under .2.2.
- SNMP versions: the operation manual says the FA-9500 uses SNMPv2C.
- Notes: The manual says the MIB downloads from the unit as `for a-fa9500-mib.zip`, which unpacks to `for a-fa9500-mib.mib`. The vendor product page lists `FA-9500 MIB File` behind a login. The public manual prints the OID list. Read-only and read/write community names are configurable, up to 19 characters. Three trap destinations and trap community names are configurable. Unit fan and power traps are enabled by default. Video traps are disabled by default. The same manual prints the default web user name `fa9500` and password `foranetwork`. FA-9520 in FA-9500 mode uses the same unit-info prefix `1.3.6.1.4.1.20175.1.301.1`. FA-9520 mode uses a separate prefix, documented below.
- Source: https://www.conferenceroomav.com/pdf/fa-9500-installation.pdf
- Source: https://www.for-a.com/products/fa9500/
- Source: https://www.manualslib.com/manual/1299114/For-A-Fa-9500.html

## FA-9520

- PEN: 20175
- Model OID, FA-9520 mode: fa952ProductName 1.3.6.1.4.1.20175.1.307.1.1
- Serial OID, FA-9520 mode: fa952SerialNumber 1.3.6.1.4.1.20175.1.307.1.4
- Firmware OID, FA-9520 mode: fa952SoftVersion 1.3.6.1.4.1.20175.1.307.1.11
- Other useful OIDs, FA-9520 mode: fa952UnitName 1.3.6.1.4.1.20175.1.307.1.3; FPGA versions .1.12 through .1.14; software options under .1.100; slots under .1.200.1 and .1.200.2.
- FA-9500 mode: a separate FA-9520 manual excerpt uses fa95ProductName, fa95SerialNumber, and fa95SoftVersion under 1.3.6.1.4.1.20175.1.301.1.
- SNMP versions: the FA-9520 operation manual says the unit uses SNMPv2C.
- Notes: The manual says the MIB downloads from the unit. The vendor download page lists FA-9520 MIB files behind a login. Public copies of those MIB files were not retrieved.
- Source: https://www.gravitymedia.com/wp-content/uploads/2022/04/FA9520-9520mode-E-E3R5-MCS.pdf
- Source: https://www.for-a.com/product-resources/downloads/

## URC-4000

- PEN: 20175
- Model OID: urc4000ProductName 1.3.6.1.4.1.20175.1.313.1.1.1
- Serial OID: urc4000SerialNumber 1.3.6.1.4.1.20175.1.313.1.1.4
- Firmware OID: urc4000SoftwareVersion 1.3.6.1.4.1.20175.1.313.1.1.10
- Other useful OIDs: fan status .1.2.1 through .1.2.4, power status .1.2.11 and .1.2.12, reference status .1.3.2, embedded-audio status .1.4.1.3.1 through .1.4.1.3.16. Traps are listed under .1.313.0.
- SNMP versions: SNMPv2C
- Notes: The operation manual says the MIB is on the supplied CD-ROM. The public manual prints the OID list. The MIB file was not retrieved.
- Source: https://manualzz.com/doc/28708572/for-a-urc-4000-4k-up-converter--urc-40ps-redundant-power-...

## HVS production switchers

- PEN: 20175
- Notes: The checked HVS-390HS operation manual text does not mention SNMP. Do not classify an HVS switcher from the MFR router OIDs. Pull request #14 already updates FOR-A MIB and OID files, so this branch does not change those files.
- Source: https://www.qed-productions.com/downloads/for-a/HVS390HS.pdf

## ServiceNow use

Classify TGR-2200 with the product MIB objects after confirming sysObjectID on a walk. For MFR, FA-9500, FA-9600, and URC-4000, use the manual OIDs and obtain the login-gated, device-hosted, or CD-ROM MIB before building a full pattern. Do not classify an HVS switcher from an SNMP System OID row in this catalog.

## MFR community defaults

- PEN: 20175
- Notes: The MFR-4000/6000 web-control manual prints default communities Read-Only `public`, Read-Write `private`, and Trap `public`. Default trap destinations are `0.0.0.0`. Pull request #14 already updates FOR-A MIB and OID files, so those files were not changed.
- Source: https://www.for-a.com/assets/mfr4000/items/MFR4000_6000_Web_Control-E-V1_04_SC.pdf
