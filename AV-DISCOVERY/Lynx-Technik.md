# Lynx Technik

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources.

## APPolo server and device MIBs

- PEN: 14755
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: device MIBs expose a product type name in the parameter table. A single numeric model OID for every product was not published. For RCT5030 software label 124, `typeName` is `1.3.6.1.4.1.14755.2.49920.124.1.1.1`.
- Serial OID: for RCT5030 software label 124, `sNumber` is `1.3.6.1.4.1.14755.2.49920.124.1.1.56`. Other products and software labels use different arcs.
- Firmware OID: for RCT5030 software label 124, `version` is `1.3.6.1.4.1.14755.2.49920.124.1.1.6`.
- MAC OID: not published in the sources checked
- Other useful OIDs: LYNX-SMI places mib-modules at 1.3.6.1.4.1.14755.1, products at .2, and traps at .3. LYNX-Server-Status places serverIsClustered at .5.1, serverIsActive at .5.2, clusterName at .5.3, clusterPrimaryServer at .5.4, and clusterSecondaryServer at .5.5.
- SNMP versions: product notes say yellobrik SNMP is provided through the SRV 1000 server module or RCT 1012 rack controller, with SNMPv2 GET, SET, WALK, and traps.
- Notes: The public directory https://download.lynx-technik.com/public/SNMP/ lists 2234 MIB files, including LYNX-SMI.mib, LYNX-Server-Status.mib, LYNX-TRAPS.mib, and per-device modules. Each downloaded file header says the contents may not be copied or disclosed without prior written consent of LYNX Technik AG. The MIB files were not committed. OID rows were indexed from the public file text and marked web-documented.
- Source: https://download.lynx-technik.com/public/SNMP/LYNX-SMI.mib
- Source: https://download.lynx-technik.com/public/SNMP/LYNX-Server-Status.mib
- Source: https://download.lynx-technik.com/public/SNMP/RCT5030_c300_sw124.mib

## ServiceNow use

Do not load the restricted MIB files from this repository. Use the indexed server-status OIDs only after a walk confirms the APPolo server implements them.
