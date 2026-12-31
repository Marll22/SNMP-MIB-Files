# Sanyo and Eiki

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

Sanyo and Eiki network projectors share the PJ Network Manager private MIBs. The IANA enterprise number used by those MIBs is 17363, SANYO DDP-BU.

## Network projectors and displays using PJ Network Manager

- PEN: 17363
- sysObjectID: a published PLC-XU106 walk returned `1.3.6.1.4.1.17363.101.101.102.101.105`, which is the PXUPjNet product node. Other product nodes in the public MIB set are listed below. A walk is required before treating one product node as universal.
- sysDescr pattern: the same PLC-XU106 walk returned sysDescr `1.001 00000 01012`. That string is a firmware-style value, not a model name.
- Model OID: depends on the product MIB. PXUPjNet pjModelName is `1.3.6.1.4.1.17363.101.101.102.101.105.108`. XUPjNet pjModelName is `1.3.6.1.4.1.17363.101.101.102.101.104.109`. The PLC-XU106 walk returned `"XU106"` at `.105.108.0`.
- Serial OID: not defined in the public MIB files checked
- Firmware OID: not defined in the public MIB files checked
- MAC OID: not defined in the public MIB files checked
- Other useful OIDs: on PXUPjNet, pjDriveTime is `1.3.6.1.4.1.17363.101.101.102.101.105.101` and pjPowerStatus is `.105.102`. On XUPjNet, pjLampTime is `1.3.6.1.4.1.17363.101.101.102.101.104.108.103`, pjLampStatus is `.104.108.102`, and inside temperatures are under `.104.107.102`. The PLC-XU106 walk also returned three temperature values under `.105.106.102`.
- SNMP versions: the network manuals describe an SNMP agent and traps. They do not name v1, v2c, or v3.
- Notes: Sanyo and Eiki manuals say the private MIB is `Mibinfo/XUPjNet.mib` on the supplied CD-ROM, that SNMP access is read-only, and that the default refer community is `public`. Eiki publishes PJNet Manager v1.25 at https://www.eiki.com/download/pjnet-manager-software-v1-25/. That zip contains ten SMIv1 MIB files: 12PjNet, 13PjNetPlus2, 14PjNet, 18PjNet2, 42WV2, 52LdNet, monitorPjNet, PXU2PjNet, PXUPjNet, and XUPjNet. Six of those module names start with a digit and fail smilint. The other four fail smilint because OBJECT-TYPE is not imported from RFC-1212, STATUS current is used in an SMIv1 MIB, and enumerations include zero. The MIB files were not added. Numeric OIDs extracted from those files are in `OID/S/Sanyo/OIDS.csv` as web-documented rows.

Product nodes:

| Module | Product node |
| --- | --- |
| 14PjNet | 1.3.6.1.4.1.17363.101.101.102.101.101 |
| 12PjNet | 1.3.6.1.4.1.17363.101.101.102.101.102 |
| 13PjNetPlus2 | 1.3.6.1.4.1.17363.101.101.102.101.103 |
| XUPjNet | 1.3.6.1.4.1.17363.101.101.102.101.104 |
| PXUPjNet | 1.3.6.1.4.1.17363.101.101.102.101.105 |
| 18PjNet2 | 1.3.6.1.4.1.17363.101.101.102.101.106 |
| PXU2PjNet | 1.3.6.1.4.1.17363.101.101.102.101.107 |
| monitorPjNet | 1.3.6.1.4.1.17363.101.101.102.102.101 |
| 42WV2 | 1.3.6.1.4.1.17363.101.101.101.101.101 |
| 52LdNet | 1.3.6.1.4.1.17363.101.101.101.102.101 |

- Source: https://www.eiki.com/download/pjnet-manager-software-v1-25/
- Source: https://www.audiogeneral.com/Sanyo/plcxu106_network.pdf
- Source: https://stackoverflow.com/questions/8909799/control-sanyo-projector-with-snmp
- Source: https://www.manualsdir.com/manuals/81972/eiki-qxxavc922-p.html?page=59

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware. Model and lamp OIDs differ by product node, so the pattern must select the node from sysObjectID.

## Eiki LC-XL100A and XL200A trap community

- PEN: 17363
- Notes: The LC-XL100A/XL200A network manual says Refer community default is `public` and trap community default is `public`. Access is read-only.
- Source: https://www.audiogeneral.com/eiki/lcxl200a_network.pdf
