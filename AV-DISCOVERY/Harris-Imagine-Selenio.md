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

## ServiceNow use

After a walk shows the Selenio tree, read serial and interface version with the slot index of the module. Do not invent a sysObjectID. Older Leitch frames need the missing `leitch.mib` before private OIDs can be mapped.

## Magellan SDNO Controller

- PEN: 29286
- Notes: The SDNO Controller manual says the controller runs an SNMP agent and names MIBs `InfrastructureNetwork29286.mib`, `SDNO_Controller.mib`, and `Routing.mib`. MIBs download from `http://<controller>/mib/`. The fetched text says to add community `public` and community `private` for READ WRITE. Magellan control panels use CCSP and LRC. The checked panel manual does not describe a panel SNMP agent. NUCLEUS SNMP Device Control is an SNMP manager option. Public Magellan MIB files were not retrieved, and the checked pages do not print numeric OIDs.
- Source: https://manualzz.com/doc/26726914/imagine-communications-magellan-sdno-controller-sdn-orche...
