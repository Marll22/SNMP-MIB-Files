# Harris / Imagine Selenio

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources.

## Selenio ENC1

- PEN: 290. The repository IANA CSV currently names PEN 290 `L3Harris Corporation`.
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published as a single scalar in the ENC1 MIB checked
- Serial OID: `1.3.6.1.4.1.290.9.3.3.21.6.3.5.1.1` (`enc1SerialNumberValue`), indexed by `slotId`
- Firmware OID: `1.3.6.1.4.1.290.9.3.3.21.6.3.3.1.1` (`enc1InterfaceVersionValue`); other version text is `enc1VersionValueValue` `1.3.6.1.4.1.290.9.3.3.21.6.3.4.1.1`
- MAC OID: not published in the sources checked
- Other useful OIDs: custom name `enc1CustomNameValue` `1.3.6.1.4.1.290.9.3.3.21.6.3.2.1.1`. Base objects are in `InfrastructureNetwork` under `1.3.6.1.4.1.290.9.3`.
- SNMP versions: not published in the sources checked
- Notes: Selenio manuals say MIB files are downloaded from the frame: `http://<controller>/InfrastructureNetwork.mib` and `http://<controller>/mib/slot<slot>/snmp.mib`. Imagine's customer portal says software downloads require an active support contract. The files added as `H/Harris/INFRASTRUCTURENETWORK-MIB.mib` and `H/Harris/ENC1-MIB.mib` were copied from the public repository https://github.com/tyupiavto/DigitalTVRepo-RegionMonitoringWeb-. `smilint -l 3` reports index range warnings on both modules. The ENC1 module compiled with pysmi after `InfrastructureNetwork` was available.
- Sources: Selenio SEL-1DEC1 manual MIB download procedure; public GitHub copies of the MIB files

## Older Leitch / Harris X50 and 6800+ 

Manuals say `leitch.mib` and `ccsAlarm.mib` were downloadable from the vendor website. Those files were not found in this pass. X100 manuals mention `InfrastructureNetwork29286.mib`, which was also not found as a separate public file.

## Platinum MX and Platinum routers

- PEN: 29286
- Notes: The Platinum MX datasheet lists SNMP protocol support and ordering code `PT-SNMP-128`, an SNMP license per 128 inputs and outputs. The Platinum Frame and Modules manual says SNMP is routed directly to the frame and that the PT-RES serial number is used for licensing options such as SNMP. Neither source prints a factory community, a MIB filename, or numeric OIDs. The DataMiner Imagine Platinum Router connector uses SNMP port 161 by default and shows communities `public` and `private` as examples. The Harris Platinum Router connector page says the default get community is `public` and the default set community is `private`. Those are connector defaults. Public Platinum MIB files were not retrieved.
- Source: https://imaginecommunications.com/content/uploads/2024/11/Platinum-MX-Datasheet.pdf
- Source: https://docs.dataminer.services/connector/doc/Imagine_Communications_Platinum_Router.html
- Source: https://docs.dataminer.services/connector/doc/Harris_Platinum_Router.html

## ServiceNow use

After a walk shows the Selenio tree, read serial and interface version with the slot index of the module. Do not invent a sysObjectID. Older Leitch frames need the missing `leitch.mib` before private OIDs can be mapped.

## Magellan SDNO Controller

- PEN: 29286
- Notes: The SDNO Controller manual says the controller runs an SNMP agent and names MIBs `InfrastructureNetwork29286.mib`, `SDNO_Controller.mib`, and `Routing.mib`. MIBs download from `http://<controller>/mib/`. The fetched text says to add community `public` and community `private` for READ WRITE. Magellan control panels use CCSP and LRC. The checked panel manual does not describe a panel SNMP agent. NUCLEUS SNMP Device Control is an SNMP manager option. Public Magellan MIB files were not retrieved, and the checked pages do not print numeric OIDs.
- Source: https://manualzz.com/doc/26726914/imagine-communications-magellan-sdno-controller-sdn-orche...

## Platinum IP3 Controller

- PEN: 29286
- Notes: The Platinum IP3 Controller manual 175-100449-00 says controller 1.3 supports SNMP for switching, parametric control, and traps. Generic MIBs are `infrastructurenetwork29286.mib`, `IP3_Controller.mib`, and `routing.mib`. The trap example uses community `public`. That example is not labeled as a factory default. Numeric OIDs were not printed, and public copies of those MIB files were not retrieved.
- Source: https://manualzz.com/doc/6976632/imagine-communications-platinum-ip3-ip3-controller-instal...

## Selenio TCIP1 and ENC2

- Notes: DataMiner connectors poll Selenio TCIP1 and ENC2 over SNMP and display serial number and software version. The connector pages do not print numeric OIDs. TCIP1 connector defaults are get `public` and set `private`. ENC2 connector defaults are get `public` and set `public`, port 161, slot address 1-14. Those are connector defaults. Do not apply the ENC1 serial OID unless a walk shows the ENC1 tree.
- Source: https://docs.dataminer.services/connector/doc/Imagine_Communications_Selenio_TCIP1.html
- Source: https://docs.dataminer.services/connector/doc/Imagine_Communications_Selenio_ENC2.html

## Predator II multiviewers

- PEN: 29286
- Notes: The Predator II-GRF manual says ZConfigurator enables SNMP with Activate SNMP Agent plus an IP address and subnet mask. The Predator II-GX manual says Community name is a read-only field and does not print the value. The GRF System tab shows serial number and software version in ZConfigurator. Numeric SNMP OIDs were not printed. No public Predator MIB was found.
- Source: https://www.manualslib.com/manual/3546910/Imagine-Platinum-Predator-Ii-Grf-1ru.html?page=47
- Source: https://www.manualslib.com/manual/2075533/Imagine-Platinum-Predator-Ii-Gx-2ru.html?page=78

## Selenio 6800+ ETH

- PEN: 29286 for Imagine Communications. Older Leitch notes use PEN 3142. Confirm the enterprise with a walk.
- Notes: The FR6802+QXF manual says SNMP on 6800+ ETH is optional, default port 161, and that read and write communities must match the MIB browser. Factory community defaults were not printed. Trap destinations use IP Address:Port Address:SNMP version. The manual names `leitch.mib` and `ccsAlarm.mib`. A 6800+ ETHSNMP module can monitor the host frame and up to three other frames. Public MIB copies were not retrieved.
- Source: https://manualzz.com/doc/6797821/imagine-communications-fr6802-qxf-selenio-6800-frame--680...

## Platinum default IP addresses

- PEN: 29286
- Notes: The Platinum IP3 frame manual lists rear Ethernet defaults `192.168.100.250` and `192.168.101.250`. The IP3 Controller manual lists factory hardware IPs `192.168.100.247` on ENET1 and `192.168.100.249` on ENET5. The PM-FR-5 manual prints default IP `192.168.100.250`. These are network defaults, not SNMP communities.
- Source: https://manualzz.com/doc/6633533/imagine-communications-platinum-ip3-platinum-ip3-frame-an...
- Source: https://manualzz.com/doc/6976632/imagine-communications-platinum-ip3-ip3-controller-instal...
- Source: https://guidessimo.com/document/1442255/imagine-communications-platinum-pm-fr-5-installation-and-operation-manual-516.html

## Platinum SX Pro and HView IP

- PEN: 29286. Older Leitch notes use PEN 3142.
- Notes: SX Pro Designer exposes RW Community, trap destination, and a traps enable control. The fetched procedure does not print a factory RW Community. Named MIBs include `ZANDAR-ARM-MIB.txt` and `MULTIVIEWERSYSTEM.mib`. HView IP default addresses are `192.168.100.250` and `192.168.100.251`. The HView IP trap procedure says the community is usually `Public`.
- Source: https://manualzz.com/doc/44338190/imagine-communications-platinum-sx-pro-multiviewer--plati...
- Source: https://manualzz.com/doc/28067944/imagine-communications-platinum-sx-pro-hview-ip-multiview...

## Selenio MCP community recheck and X50 SNMP initials

- Notes: MCP1 and SEL-FR3 manuals say one SNMP community string is used for read and write. Neither checked manual prints a factory community. DataMiner MCP3 get and set defaults of `public` are connector defaults. The X50 manual prints default SNMP port 161, separate read and write community fields, default system description `Leitch SNMP Agent`, and default trap port 162. Factory X50 community values were not printed.
- Source: https://manualzz.com/doc/31755659/imagine-communications-selenio-mcp1-media-convergence-pla...
- Source: https://www.scribd.com/document/467600801/01-X50
