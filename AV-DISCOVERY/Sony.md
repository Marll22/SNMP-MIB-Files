# Sony

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## Professional projectors with SNMP service

- PEN: 122
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: Sony protocol manual says SNMP is supported and IPv6 is not. The public manual does not list private OIDs. Domotz lists SONY-PROJECTOR-MIB and SONY-PRO-MIB, but those files were not found in LibreNMS, hsnodgrass, or the repository. The existing S/Sony/SONY-MIB.mib is the generic Sony enterprise MIB, not a projector MIB.
- SNMP versions: not published in the sources checked
- Notes: Sony help guide for VPL-XW series says the factory community name is public and SNMP must be started in Advanced Settings.
- Source: https://helpguide.sony.net/vpl/xw8100/v1/en/contents/TP1001689514.html

## SNC network cameras

- PEN: 122
- sysObjectID: `1.3.6.1.4.1.122.8501`
- sysDescr pattern: CGI inquiry returns the model name. The SNC-CS3 example is `SONY Network Camera SNC-CS3`.
- Notes: The camera manuals say MIB-2 objects can be read and that coldStart and authentication-failure traps are supported. Default read community is `public`. A private camera MIB is obtained from a Sony sales office.
- Source: https://www.sony.com/electronics/support/res/manuals/4199/b3745793957606ad9e40e6e3f18ad27f/41992701M.pdf

## HDC camera control units

- PEN: 122
- Notes: HDCU-3100, HDCU-3170, HDCU-3500, HDCU-5000, and HDCU-5500 manuals say SNMP requires optional HZCU-SNMP50 software. The web menu can enable SNMP v1 and v2c. The printed read-only community default is `sony`. The manuals allow up to three trap destinations. No public HDC MIB or numeric private OID was found.
- Source: https://alliedbroadcastgroup.com/wp-content/uploads/2022/11/Sony-HDCU-3500-HDCU-5000-and-HDCU-5500-Operation-Manual.pdf
- Source: https://pro.sony/en_GB/products/software-licenses-and-upgrades/hzcu-snmp50

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.

## MLS-X1

- PEN: 122
- Notes: SNMP requires optional license `MZS-X1SN`. MLS Manager exposes the SNMP agent. The user guide prints default communities read-only `public`, read-write `private`, and trap `unknown`. The checked guide pages do not print a MIB filename, a sysObjectID, or numeric OIDs.
- Source: https://www.manualslib.com/manual/3025756/Sony-Mls-X1.html?page=485
- Source: https://pro.sony/ue_US/products/video-switchers/mls-x1

## XVS ST2110 SNMP initials

- PEN: 122
- Notes: The XVS-9000-C service manual says the ST2110 board SNMP function needs the option license. Page 45 prints initial SNMP port 161, initial community name `public`, and initial version V2C. No MIB filename or numeric OID was printed.
- Source: https://www.manualslib.com/manual/2908844/Sony-Xvs-9000-C.html?page=45

## VPL-PHZ61 and VPL-PHZ51

- PEN: 122
- Notes: The help guide lists SNMP as a supported control protocol and lists Start SNMP Service, Community name, Rights, and trap destinations. The fetched help guide does not print an SNMP community default. Advertisement and PJ Talk community factory default is `SONY`. Do not treat `SONY` as the SNMP community. A Manualzz copy of a protocol manual supported-command list lists SNMP UDP 161 factory OFF for the PHZ61 series. The official Sony support manuals page returned HTTP 403 from this environment.
- Source: https://helpguide.sony.net/vpl/phz51/v1/en/print.pdf
- Source: https://manualzz.com/doc/83506040/sony-vpl-phz61-manual
