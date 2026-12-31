# Evertz

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources.

## 7800FC frame controller

- PEN: 6827
- sysObjectID: a Checkmk plugin detects the 7800 series frame controller when sysObjectID starts with `1.3.6.1.4.1.6827.10.216` or `1.3.6.1.4.1.6827.10.232`, or when `1.3.6.1.4.1.6827.10.17.2.1.0` is present
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: the same plugin polls frame status and PSU status under `1.3.6.1.4.1.6827.10`. The exact column mapping is in the plugin source.
- SNMP versions: the 7800FC manual documents SNMP v1 and SNMP v3 setup
- Notes: The 7800FC manual says the factory default read community is `public` and the factory default read/write community is `private`. Traps can be sent to up to ten destinations. Evertz manuals say to contact Evertz for the MIB. The repository already contains `EVERTZ-ROOT.mib`, `MSC5601-MIB.mib`, and related modules. Those objects are now indexed in `OID/E/Evertz/OIDS.csv`.
- Sources: https://evertz.com/resources/manuals/?id=109 ; Checkmk plugin `evertz_fc` published at https://gitea.mbirth.uk/welttv/check_mk-plugins

## 7700FC VistaLINK frame controller

- PEN: 6827
- sysObjectID: not published in the sources checked
- Notes: The 7700FC manual says the card is the SNMP gateway for VistaLINK cards in a 7700FR-C frame. Factory default read community is `public` and factory default read/write community is `private`. Trap setup accepts up to five destination IP addresses. The frame MIB can enable module status LEDs. Evertz manuals say to contact Evertz for the MIB.
- Source: https://manualzz.com/doc/81139500/evertz-7700-series--7700fc-manual
- Source: https://docs.dataminer.services/connector/doc/Evertz_7700FC.html

## EQX video router

- PEN: 6827
- sysObjectID: not published in the sources checked
- Notes: DataMiner documents two EQX SNMP MIB variants. Older EQX-FC firmware uses `eqxfc-mib`, named as OID `.58`. Newer EQX-FC4net firmware uses `eqxfc-4net-mib`, named as OID `.309`. The connector defaults are get community `public` and set community `private`. The EQX manual says EQX-FC4net uses proxy SNMP, with per-card community strings such as `public/f0s5`, while the frame controller itself still defaults to public/private. The manual says to contact Evertz for the MIB. Public copies of `eqxfc-mib` and `eqxfc-4net-mib` were not retrieved. GitHub code search for those module names returned no file.
- Source: https://docs.dataminer.services/connector/doc/Evertz_EQX.html
- Source: https://evertz.com/resources/manuals/?id=124

## EQT series routers

- PEN: 6827
- Notes: The EQT series manual documents an SNMP Setup menu for trap IP addresses and read-only and read-write community strings. VistaLINK monitoring uses SNMP. The manual says to contact Evertz for the MIB. It does not print numeric OIDs or factory community defaults. Serial control uses the Quartz protocol. Quartz Electronics Ltd. holds a separate PEN, 11378.
- Source: https://evertz.com/resources/manuals/?id=553

## ServiceNow use

Classify 7800 frame controllers with the sourced sysObjectID prefixes. Use the existing Evertz MIB objects for MSC5601. For EQX, record the DataMiner MIB variant names and do not invent card OIDs that the manuals did not print.

## Magnum and DreamCatcher

- PEN: 6827
- Notes: The MAGNUM-SDVN manual describes an SNMP Control app for monitoring SNMP-enabled devices. The checked pages do not say the Magnum server answers SNMP for its own identity. DreamCatcher sources checked use serial, web, and TCP port 5001, and do not mention SNMP. Do not reuse the 7800 frame-controller sysObjectID prefixes for these products.
- Source: https://www.manualslib.com/manual/3326348/Evertz-Magnum-Sdvn.html
- Source: https://bitfocus.io/connections/evertz-dreamcatcher

## MViP and MVP

- PEN: 6827
- Other useful OIDs: DataMiner prints MViP traps `faultVideoBlackFalse` `1.3.6.1.4.1.6827.50.297.5.0.1000` and `faultVideoBlackTrue` `1.3.6.1.4.1.6827.50.297.5.0.1001`. The stored mini-experimental module assigns `miniexprMVIP2` to `1.3.6.1.4.1.6827.50.297`.
- Notes: The MVP user's guide documents SNMP trap destination setup and does not print numeric OIDs. DataMiner connector defaults of public and private are connector defaults. No public MViP MIB file was retrieved.
- Source: https://docs.dataminer.services/connector/doc/Evertz_MViP.html
- Source: https://evertz.com/resources/manuals/?id=604

## 500FC VistaLINK frame controller

- PEN: 6827
- Notes: The 500FC manual says the card is the SNMP gateway for VistaLINK cards in a 500FR frame and belongs in slot 1. Factory default read-only community is `public` and factory default read-write community is `private`. Trap setup accepts a maximum of five destination IP addresses. The manual names frame status, card insertion and removal counters, and the 500FC software version, and does not print numeric OIDs.
- Source: https://evertz.com/resources/manuals/?id=24

## 570ITXE-HW-P60

- PEN: 6827
- Notes: The DataMiner connector polls SNMP on port 161 and displays product serial number, MAC address, and temperature. Numeric OIDs were not printed. Connector defaults of public and private are connector defaults.
- Source: https://docs.dataminer.services/connector/doc/Evertz_570ITXE-HW-P60.html

## 7801FC VistaLINK frame controller

- PEN: 6827
- SNMP versions: the 7801FC manual documents SNMP v1 and SNMP v3 setup
- Notes: Factory default read community is `public` and factory default read/write community is `private`. Trap setup accepts a maximum of ten destination IP addresses. SNMP v3 user setup accepts a maximum of ten users. Numeric OIDs were not printed.
- Source: https://evertz.com/resources/manuals/?id=112

## 500FC-DA-HD and 570FC

- PEN: 6827
- Notes: The 500FC-DA-HD manual says factory defaults are read-only `public` and read-write `private`, and that trap setup stores a maximum of five destinations. The 570EMR-AG-HUB manual says the 570FC web interface uses username `root` and password `evertz`, and that the home page lists SNMP v1 community strings and trap destinations. Factory community values for the 570FC were not printed on the fetched pages.
- Source: https://evertz.com/resources/manuals/?id=25
- Source: https://evertz.com/resources/manuals/?id=651

## Frame controller network defaults

- PEN: 6827
- Notes: The 7800FC manual network setup screen prints hostname `fc-default` and IP address `192.168.1.187`, with DHCP off. The 7700FC manual prints the same hostname and IP address defaults.
- Source: https://evertz.com/resources/manuals/?id=109
- Source: https://manualzz.com/doc/81139500/evertz-7700-series--7700fc-manual

## 5700MSC SNMP enable

- PEN: 6827
- Notes: The 5700MSC quick start guide says SNMP is disabled by default, both GigE ports are used for SNMP, and the engineering menu default password is `5700`. Factory community strings were not printed. The MIB is obtained from Evertz customer service.
- Source: https://manualzz.com/doc/62011242/evertz-5700msc-quick-start-manual

## EMR routers

- PEN: 6827
- SNMP versions: EMR-32x32-3G and EMR-64x64-3G manuals document SNMPv1 and SNMPv3 for Get/Set and for traps.
- Notes: Factory default IP on the EMR-32x32-3G is `192.168.245.17`. SNMPv1 read community default is `public` and read/write default is `private`. Numeric OIDs were not printed.
- Source: https://evertz.com/resources/manuals/?id=707
- Source: https://evertz.com/resources/manuals/?id=708

## 5601MSC

- PEN: 6827
- Notes: SNMP is off by default. Default read community is `public` and default write community is `private`. The unit can send traps to four destinations. Stored `MSC5601-MIB` uses `1.3.6.1.4.1.6827.50.78` and does not define a serial object.
- Source: https://www.manualslib.com/manual/3327169/Evertz-5601msc.html?page=102
- Source: https://www.manualslib.com/manual/3327169/Evertz-5601msc.html?page=103

## 5601MSC traps, 7800FC WebEASY, and 5700MSC-IP

- PEN: 6827
- Notes: 5601MSC page 104 says all traps except Frequency Reference failure are disabled by default. The engineering menu default password is `5601`. The 7800FC WebEASY login and password both default to `customer`. The 5700MSC-IP manual says SNMP is disabled by default, the engineering password default is `5700`, and the frame port is the primary management interface. 5700MSC-IP factory community strings were not printed.
- Source: https://www.manualslib.com/manual/3327169/Evertz-5601msc.html?page=104
- Source: https://evertz.com/resources/manuals/?id=109
- Source: https://manualzz.com/doc/80510395/evertz-5700msc-ip-user-manual

## 7700FC serial login and later WebEASY login sources

- PEN: 6827
- Notes: The 7700FC manual revision 1.4.7 prints serial login `customer` / `customer` and does not print a WebEASY login. The 7800FC manual prints WebEASY login and password `customer`. Later 7881IRDA and 7880DM-LB guides print frame-controller WebEASY read/write login `root` / `evertz` and read-only login `customer` / `customer`. Confirm the frame-controller firmware before choosing a login.
- Source: https://manualzz.com/doc/81139500/evertz-7700-series--7700fc-manual
- Source: https://evertz.com/resources/manuals/?id=109
- Source: https://evertz.com/resources/manuals/?id=106
