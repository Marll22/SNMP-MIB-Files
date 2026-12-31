# Paradise Datacom

SNMP identification notes for ServiceNow Discovery. Every OID below is taken from the committed MIB or the cited manual.

## SSPA, RCP, and vBUC

- PEN: 20712, Paradise Datacom LLC
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: `deviceID` `1.3.6.1.4.1.20712.1.1` is described as device model and serial number. `deviceType` `1.3.6.1.4.1.20712.1.4` enumerates `rmsspa(1)`, `cosspa(2)`, `rcp2fprc(3)`, `rcp21000co(4)`, `rcp21000rm(5)`, `rcp21000rcp(6)`, `buc(7)`, `rbc(8)`, and `minicosspa(9)`.
- Serial OID: no separate serial object. The manual says `deviceID` contains model and serial number.
- Firmware OID: `deviceRevision` `1.3.6.1.4.1.20712.1.3`
- MAC OID: not published in the sources checked
- Other useful OIDs: `deviceLocation` `1.3.6.1.4.1.20712.1.2`; settings table `1.3.6.1.4.1.20712.2.1.1`; thresholds table `.2.1.2`; conditions table `.2.1.3`.
- SNMP versions: outdoor SSPA manual says SNMPv1, UDP port 161. Get, GetNext, and Set are supported.
- Notes: Current public file `https://websitedownloads.teledyne.com/pages/downloads.aspx?s=stc&f=IPOS.mib` is the Paradise MIB for SSPAs, RCP controllers, and vBUCs. The vendor file imports `OBJECT-TYPE` from `RFC1155-SMI` and failed `smilint -l 3`. The committed copy imports `OBJECT-TYPE` from `RFC-1212` and leaves `enterprises`, `IpAddress`, `Counter`, `Gauge`, and `TimeTicks` imported from `RFC1155-SMI`. Object assignments are unchanged. After that change the module passed `smilint -l 3`, compiled with mibdump, and `snmptranslate` resolved `deviceID`, `deviceRevision`, `deviceType`, and `settingTextValue`. The extended tree `IPOE-MIB.txt` from the same downloads page failed `smilint` and was not committed. Q-Series and QubeFlex modem MIBs are downloaded from the modem and were not retrieved. Legacy page `paradise.murphycarpenter.com` still links `IPOS.MIB`, but that path returned HTTP 404.
- Source: https://www.teledyne-ade.com/en-us/companies/microwave/microwave-solutions-paradise/products/Pages/Software-Downloads.aspx
- Source: https://websitedownloads.teledyne.com/pages/downloads.aspx?s=stc&f=IPOS.mib
- Source: https://www.teledyne-ade.com/en-us/companies/microwave/microwave-solutions-paradise/products/Documents/Outdoor%20SSPAs/High%20Power%20Outdoor%20SSPAs%20(211670).pdf

## ServiceNow use

Classify a Paradise SSPA or RCP only after a walk confirms `1.3.6.1.4.1.20712`. Use `deviceType` for the product class and `deviceID` for the model and serial string. Use `deviceRevision` for firmware.
