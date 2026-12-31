# QNAP SNMP identification

ServiceNow Discovery and similar inventory tools can classify QNAP devices from
`sysObjectID`, `sysDescr`, and a small set of vendor scalars. This note records
the public values found while collecting QNAP MIBs. It does not replace a live
walk of a specific firmware.

## Enterprise numbers

| PEN | Organization | Role |
| --- | --- | --- |
| 24681 | QNAP SYSTEMS, INC | Legacy tree. `NAS-MIB` is `{ enterprises 24681 }` / `storageSystem` = `.1`. `NAS-ES-MIB` is `es-storageSystem` = `.2`. |
| 55062 | QNAP Systems, Inc. | Current tree, registered 2020-01-03. QNAP documents `.1` = `qts`, `.2` = `qutshero`, `.3` = `qne`. |

Sources: IANA PEN registry in `OID/IANA-ENTERPRISE-NUMBERS.csv`; QNAP marketing note “New SNMP MIB with QTS 4.5.2” (https://marketing.qnap.com/download/12822/?version=en-pdf); oid-base.com record for 55062.

No other QNAP PEN is registered. PEN 24861 is StudyStack, not QNAP. The QES 2.2 help page prints `1.3.6.1.4.1.24861.2` as the ES default OID; that is a digit transposition of `24681.2`.

## sysObjectID

Observed and documented `sysObjectID.0` (`.1.3.6.1.2.1.1.2.0`) values:

| sysObjectID | Meaning | Evidence |
| --- | --- | --- |
| `1.3.6.1.4.1.24681` | Legacy QTS / Turbo NAS agent | FusionInventory walk of TS-221 (`Linux TS-221 4.3.3`); LibreNMS snmprec `qnap.snmprec` (`Linux hostname 4.2.2`); BMC Helix models TS-809U, TS-832X, TS-853U-RP |
| `1.3.6.1.4.1.55062` | Current QNAP enterprise root | BMC Helix models TS-1253DU-RP and TVS-472XT |
| `1.3.6.1.4.1.55062.1` | QTS | QNAP QTS 5.2 docs: default OID `1.3.6.1.4.1.55062`; SNMP::Info treats `.55062.1` as QTS |
| `1.3.6.1.4.1.55062.2` | QuTS hero | QNAP QTS 4.5 MIB page; SNMP::Info treats `.55062.2` as QuTS hero |
| `1.3.6.1.4.1.55062.3` | QNE | Documented in the QTS 4.5.2 MIB structure table. `QNE-MIB` extracted from QuCPE firmware defines this node. No public device walk of this value was found. |
| `1.3.6.1.4.1.55062.31` | QSW managed switch | Live SNMPv3 walk of QSW-M3216R-8S8T, 2026-12-12. The same walk found no rows under `1.3.6.1.4.1.55062`. |

GLPI Agent and FusionInventory `sysobject.ids` map both `24681` and `55062` to `Qnap STORAGE`.

Some older agents omit `sysObjectID`. LibreNMS issue 5229 records a TS-431 that answered `sysDescr` but not `sysObjectID`. Discovery should therefore also inspect `sysDescr` and ENTITY-MIB.

QTS 4.5.x and QTS 5.1.x help pages still print the default OID as `1.3.6.1.4.1.24681.2`. That suffix is the ES / QES node `es-storageSystem`, not the Turbo NAS `storageSystem` node. Treat the printed value as documentation drift. Prefer the live `sysObjectID` and the MIB files.

## sysDescr patterns

Public walks and vendor libraries show these `sysDescr.0` forms:

| Pattern | Example | Notes |
| --- | --- | --- |
| `Linux <model> <firmware>` | `Linux TS-221 4.3.3` | FusionInventory issue 24 |
| `Linux <platform> <firmware>` | `Linux TS-X31 4.2.2` | LibreNMS issue 5229 and snmprec `qnap_ts431` |
| `Linux <hostname> <firmware>` | `Linux hostname 4.2.2` | LibreNMS snmprec for TVS-871U-RP. Model is not always in `sysDescr`. |
| `Linux <model> <qts-firmware>` | `Linux TS-X41 5.2.5.3145` | SNMP::Info::Layer7::QNAP |
| `Linux <model> h<hero-firmware>` | `Linux TS-X73A h5.2.10.3577` | SNMP::Info. A leading `h` on the firmware token identifies QuTS hero when `sysObjectID` is generic. |
| `SNMPV2` | `SNMPV2` | QSW-M3216R-8S8T walk on 2026-12-12. `sysName` was the model string `QSW-M3216R-8S8T`. Do not classify this switch from `sysDescr` alone. |
| QSW firmware token in `sysDescr` | not publicly walked | QSS 4.6.0 build 20261218 release notes dated 2026-12-24 say firmware version is now reported in the MIB and `sysDescr`. No public walk of that build was found. The QSW FAQ last modified 2026-12-07 still lists only RFC1213-MIB, IF-MIB, and SNMPv2-MIB. |

Useful regular expressions:

```
^Linux (?:TS|TVS|TBS|HS|SS|IS|TES|ES|GM|TL|TR|QGD|QVP)-\S+
^Linux TS-
^Linux\s+(?:(?:TS|TVS|TBS|HS|SS|IS|TES|ES|GM|TL|TR|QGD|QVP)-\S+|QBoat\S*)\s+([hH]?(?:\d+\.){2,3}\d+)
```

Checkmk `DETECT_QNAP` matches `sysDescr` starting with `Linux TS-` or `NAS Q`.
LibreNMS matches `sysObjectID` `.1.3.6.1.4.1.24681`, or `sysDescr` `Linux TS-` plus `ENTITY-MIB::entPhysicalMfgName.1` starting with `QNAP Systems`.
GLPI Agent matches `Linux TS-\d+`.

`sysDescr` alone misses TVS and other families whose description uses the hostname. Combine it with `sysObjectID` or ENTITY-MIB manufacturer.

## Model, serial, firmware, hostname

Scalars are instance `.0` unless noted.

### Current QTS (`QTS-MIB`, `.1.3.6.1.4.1.55062.1`)

| Field | Object | OID |
| --- | --- | --- |
| Model | `systemModel` | `1.3.6.1.4.1.55062.1.12.3.0` |
| Hostname | `hostname` | `1.3.6.1.4.1.55062.1.12.4.0` |
| Serial | `serialNumber` | `1.3.6.1.4.1.55062.1.12.5.0` |
| Firmware | `firmwareVersion` | `1.3.6.1.4.1.55062.1.12.6.0` |
| Uptime | `sysUptime` | `1.3.6.1.4.1.55062.1.12.21.0` |

Enclosure serial is also in `enclosureSerialNum` (`1.3.6.1.4.1.55062.1.10.34.1.4`).

### QuTS hero (`QUTS-MIB`, `.1.3.6.1.4.1.55062.2`)

| Field | Object | OID |
| --- | --- | --- |
| Model | `systemModel` | `1.3.6.1.4.1.55062.2.12.3.0` |
| Hostname | `hostname` | `1.3.6.1.4.1.55062.2.12.4.0` |
| Serial | `serialNumber` | `1.3.6.1.4.1.55062.2.12.5.0` |
| Firmware | `firmwareVersion` | `1.3.6.1.4.1.55062.2.12.6.0` |

### Legacy NAS-MIB (`.1.3.6.1.4.1.24681.1`)

| Field | Object | OID |
| --- | --- | --- |
| Model | `modelName` | `1.3.6.1.4.1.24681.1.2.12.0` |
| Hostname | `hostName` | `1.3.6.1.4.1.24681.1.2.13.0` |
| Model, extended | `modelNameEX` | `1.3.6.1.4.1.24681.1.3.12.0` |
| Hostname, extended | `hostNameEX` | `1.3.6.1.4.1.24681.1.3.13.0` |
| Enclosure model | `enclosureModel` | `1.3.6.1.4.1.24681.1.4.1.1.1.1.1.2.1.3` |
| Enclosure serial | `enclosureSerialNum` | `1.3.6.1.4.1.24681.1.4.1.1.1.1.1.2.1.4` |

`NAS-MIB` has no dedicated chassis serial or firmware scalar. SNMP::Info falls back to ENTITY-MIB for serial, and to the firmware token in `sysDescr` or `entPhysicalSoftwareRev` / `entPhysicalFirmwareRev`. LibreNMS `LibreNMS/OS/Qnap.php` reads `NAS-MIB::enclosureModel`, `NAS-MIB::enclosureSerialNum`, and `ENTITY-MIB::entPhysicalFirmwareRev`.

The `NAS-MIB` DESCRIPTION of `hostName` incorrectly says “Model name”; the object is the host name.

### QNE (`QNE-MIB`, `.1.3.6.1.4.1.55062.3`)

| Field | Object | OID |
| --- | --- | --- |
| Model | `systemModel` | `1.3.6.1.4.1.55062.3.12.3.0` |
| Hostname | `hostname` | `1.3.6.1.4.1.55062.3.12.4.0` |
| Serial | `serialNumber` | `1.3.6.1.4.1.55062.3.12.5.0` |
| Firmware | `firmwareVersion` | `1.3.6.1.4.1.55062.3.12.6.0` |
| Uptime | `sysUptime` | `1.3.6.1.4.1.55062.3.12.21.0` |

### QES / ES (`NAS-ES-MIB`, `.1.3.6.1.4.1.24681.2`)

| Field | Object | OID |
| --- | --- | --- |
| Model | `es-ModelName` | `1.3.6.1.4.1.24681.2.2.12.0` |
| Hostname | `es-HostName` | `1.3.6.1.4.1.24681.2.2.13.0` |
| Uptime | `es-SystemUptime` | `1.3.6.1.4.1.24681.2.2.4.0` |

Centreon detects ES by a successful get of `es-SystemUptime`. `NAS-ES-MIB` does not define a chassis serial or firmware scalar.

### Standard fallbacks

| Field | OID |
| --- | --- |
| `sysDescr` | `1.3.6.1.2.1.1.1.0` |
| `sysObjectID` | `1.3.6.1.2.1.1.2.0` |
| `sysName` | `1.3.6.1.2.1.1.5.0` |
| ENTITY manufacturer | `1.3.6.1.2.1.47.1.1.1.1.12.1` (`entPhysicalMfgName`) |
| ENTITY model | `1.3.6.1.2.1.47.1.1.1.1.13.1` (`entPhysicalModelName`) |
| ENTITY serial | `1.3.6.1.2.1.47.1.1.1.1.11.1` (`entPhysicalSerialNum`) |
| ENTITY firmware | `1.3.6.1.2.1.47.1.1.1.1.9.1` (`entPhysicalFirmwareRev`) |
| ENTITY software | `1.3.6.1.2.1.47.1.1.1.1.10.1` (`entPhysicalSoftwareRev`) |

LibreNMS snmprec for TVS-871U-RP shows manufacturer `QNAP`, model `TVS-871U-RP`, and serial `Q157I12451` on the chassis ENTITY row.

## Suggested classification order

1. If `sysObjectID` starts with `1.3.6.1.4.1.55062.2`, classify as QuTS hero and read the `.55062.2.12` scalars.
2. If `sysObjectID` starts with `1.3.6.1.4.1.55062.3`, classify as QNE and read the `.55062.3.12` scalars.
3. If `sysObjectID` starts with `1.3.6.1.4.1.55062.1` or equals `1.3.6.1.4.1.55062`, classify as QTS and read the `.55062.1.12` scalars. If those scalars are empty, retry the QuTS hero scalars.
4. If `sysObjectID` starts with `1.3.6.1.4.1.24681`, classify as legacy QNAP. Probe `es-SystemUptime` to separate ES/QES from Turbo NAS.
5. If `sysObjectID` is `1.3.6.1.4.1.55062.31`, classify as a QSW managed switch. Expect standard IF-MIB and SNMPv2-MIB only. On QSS 4.6.0 build 20261218 and later, also read `sysDescr` for the firmware token named in the 2026-12-24 release notes.
6. If `sysObjectID` is missing, use `sysDescr` plus ENTITY-MIB manufacturer `QNAP` / `QNAP Systems`.
7. Prefer `firmwareVersion` from the 55062 tree. Otherwise parse the firmware token from `sysDescr`, keeping a leading `h` for QuTS hero. Use ENTITY-MIB only when those are absent.

## MIB download locations

| OS | Where the device serves the MIB |
| --- | --- |
| QTS 5.2.x / 6.1.x, QuTS hero h5.2.x / h6.1.x | Control Panel > Network & File Services > SNMP > Download. File name `NAS.mib`. QTS 6.1 docs still print default OID `1.3.6.1.4.1.55062`. |
| QES 2.1.x / 2.2.x | Same SNMP page. File name `NAS.mib`. |
| QNE Network 1.0.x, QNE ADRA 1.0.x | Control Panel > Services > SNMP Service > Download. Docs call it the device MIB file and do not publish the file name. |
| QSW managed switches, QSS / QSS Pro 4.6.0+ | No private MIB download. The 2026-12-07 FAQ lists RFC1213-MIB, IF-MIB, and SNMPv2-MIB only. |

Official firmware images now ship newer modules. QTS 5.2.12 and QTS 6.1 `NAS.mib` carry `LAST-UPDATED "202611110000Z"`. QTS 6.1 `QTS-MIB` adds `volumeIOPSRead`, `volumeIOPSWrite`, and `volumeLatency` on `volumeTableEntry`. QTS 6.1 `NAS-MIB` comments out the legacy `diskPerformance` table; QTS 5.2.12 still defines it. QuTS hero h5.2.12 and h6.1.0.3700 ship a hero tree dated `202611120000Z`, published on the device as module `QTS-MIB` with `{ qnap 2 }`. That revision adds `sharedFolderIOPSRead`, `sharedFolderIOPSWrite`, and `sharedFolderLatency` on `sharedFolderTableEntry`, and uses the same agent SYNTAX corrections as QTS 6.1 for `cacheStatus`, `sysUPSStatus`, and `upsStatus`. QES 2.2.1 firmware `NAS.mib` uses module name `NAS-MIB` on `1.3.6.1.4.1.24681.2` and adds HA scalars under `es-HAInfo` = `1.3.6.1.4.1.24681.2.2.28`, including `es-HARole` at `.5`. QuCPE firmware `qne-firmware_1.0.7.q329_amd64_stable.deb` and QNE ADRA firmware `qne-adra-d-firmware_1.0.7.q326_amd64_stable.deb` ship the same `/usr/share/snmp/mibs/QNE.txt`, module `QNE-MIB` on `1.3.6.1.4.1.55062.3`. Older QuCPE firmware `qne-firmware_1.0.2.q304_amd64.deb` ships a byte-identical `QNE.txt`. QuTScloud c5.2.12 ships a QTS `NAS.mib` dated `202611110000Z` with the same object set as QTS 5.2.12; the QTS 5.2.12 copy keeps longer memory DESCRIPTION text. QBoat Sunny, QGD-1602, QMiroPlus-201W, and HS-251 QTS 5.2.12 firmware ship the same `NAS.mib` bytes as TS-X53D 5.2.12. QVP-21A 2.7.5 firmware ships a QTS `NAS.mib` dated `202611110000Z` with the same objects and shorter memory DESCRIPTION text. The bundled QVR Pro 2.7.5 package contains no private surveillance MIB. QuTS hero QuX05 h5.2.12 ships the same hero `NAS.mib` as TS-X73A h5.2.12. Mustang-200 5.2.9 still ships the 2020-02-20 module. QES 2.2.1 ES-SINGLE firmware ships a `NAS.mib` with the same 170 objects as the dual-controller ES module. QTS 4.2.6 TS-210 and QTS 4.3.6 TS-X31 ship older legacy `NAS-MIB` files with no `LAST-UPDATED` clause. QTS 4.2.6 SS-439 firmware ships the same legacy `NAS.mib` bytes as TS-210 4.2.6. QTS 4.3.6 IS-400 firmware ships the same legacy `NAS.mib` bytes as TS-X31 4.3.6. QTS 4.3.3 HS-210 and QTS 4.3.4 TS-1269U ship older `NAS-MIB` files with no `LAST-UPDATED` clause. QTS 5.2.7 TS-X31X still ships the 2020-02-20 module. QTS 5.2.12 TS-X33 and TS-X41 firmware ship the same `NAS.mib` bytes as TS-X53D 5.2.12. QuTS hero TS-X88A h6.1.0.3700 ships the same hero `NAS.mib` as TS-X73A h6.1.0.3700.

## Sources

- https://docs.qnap.com/operating-system/qts/5.2.x/en-us/downloading-the-snmp-mib-AAB5A006.html
- https://docs.qnap.com/operating-system/qts/6.1.x/qts6.1.x-ug-en-us.pdf
- https://www.qnap.com/en/how-to/faq/article/which-mibs-are-supported-by-qsw-managed-switches
- https://www.qnap.com/en/release-notes/qss/4.6.0/20261218
- https://github.com/doku-code/homelab-iac/blob/master/docs/architecture/topology-in-grafana.md
- https://github.com/netdata/netdata/blob/master/src/go/plugin/go.d/config/go.d/snmp.trap-profiles/default/qnap-systems-inc.yaml
- https://docs.qnap.com/operating-system/quts-hero/6.0.x/en-us/downloading-the-snmp-mib-AAB5A006.html
- https://docs.qnap.com/operating-system/qts/4.5.x/en-us/GUID-0FEFB116-5B8B-4406-8C12-D95CF336702C.html
- https://docs.qnap.com/operating-system/qes/2.2.x/en-us/snmp-management-information-base-mib-8BF32338.html
- https://www.qnap.com/en/release-notes/qes/2.2.1/20261215
- https://download.qnap.com/Storage/QES/ES-DUAL/ES-DUAL_20261215-2.2.1.2611.zip
- https://docs.qnap.com/operating-system/qne-network/1.0.x/en-us/downloading-the-snmp-mib-9D92F2E9.html
- https://qne-archive.qnap.com/repo/pool/stable/q/qne-firmware/qne-firmware_1.0.7.q329_amd64_stable.deb
- https://qne-archive.qnap.com/repo/pool/stable/q/qne-firmware/qne-adra-d-firmware_1.0.7.q326_amd64_stable.deb
- https://download.qnap.com/Storage/QuTScloud/TS-KVM-CLD/QuTScloud_c5.2.12.3686.VMware.zip
- https://download.qnap.com/Storage/QuTShero/TS-X73A/TS-X73A_20261217-h5.2.12.3716.zip
- https://download.qnap.com/Storage/QuTShero/TS-X73A/TS-X73A_20261206-h6.1.0.3700.zip
- https://download.qnap.com/Storage/QB-103/QB-103_20261216-5.2.12.3715.zip
- https://download.qnap.com/Storage/QGD-1602/QGD-1602_20261216-5.2.12.3715.zip
- https://download.qnap.com/Storage/MiroKing/QMiroPlus_20261216-5.2.12.3715.zip
- https://download.qnap.com/Storage/HS-251/HS-251_20261216-5.2.12.3715.zip
- https://download.qnap.com/Storage/QuTShero/QuX05/QuX05_20261217-h5.2.12.3716.zip
- https://download.qnap.com/Storage/Mustang-200/Mustang-200_20260514-5.2.9.3499.zip
- https://download.qnap.com/Storage/QES/ES-SINGLE/ES-SINGLE_20261215-2.2.1.2878.zip
- https://download.qnap.com/Storage/TS-210TurboNAS/TS-210_20240618-4.2.6.zip
- https://download.qnap.com/Storage/TS-X31/TS-X31_20240619-4.3.6.2805.zip
- https://download.qnap.com/Storage/SS-439ProTurboNAS/SS-439_20240618-4.2.6.zip
- https://download.qnap.com/Storage/IS-400/IS-400_20240619-4.3.6.2805.zip
- https://download.qnap.com/Storage/HS-210/HS-210_20240619-4.3.3.2784.zip
- https://download.qnap.com/Storage/TS-1269U/TS-1269U_20240618-4.3.4.2814.zip
- https://download.qnap.com/Storage/TS-X31X/TS-X31X_20251024-5.2.7.3297.zip
- https://download.qnap.com/Storage/TS-X33/TS-X33_216G_20261216-5.2.12.3715.zip
- https://download.qnap.com/Storage/TS-X41/TS-131P_231P_431P_X31%2B_X31K_20261216-5.2.12.3715.zip
- https://download.qnap.com/Storage/QuTShero/TS-X88A/TS-X88A_20261206-h6.1.0.3700.zip
- https://download.qnap.com/Surveillance/QVP/XXA/QVP-XXA_20261124-2.7.5.1789.zip
- https://download.qnap.com/Surveillance/QVP/21A/QVP-21A_20261124-2.7.5.1789.zip
- https://qne-archive.qnap.com/repo/pool/stable/q/qne-firmware/qne-firmware_1.0.2.q304_amd64.deb
- https://marketing.qnap.com/download/12822/?version=en-pdf
- https://docs.helixops.ai/bin/IT-Operations-Management/Discovery/BMC-Discovery/Configipedia/What-you-can-discover/Supported-SNMP-Devices/QNAP-Systems/
- https://github.com/netdisco/snmp-info/blob/master/lib/SNMP/Info/Layer7/QNAP.pm
- https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/qnap.yaml
- https://github.com/librenms/librenms/blob/master/LibreNMS/OS/Qnap.php
- https://github.com/librenms/librenms/blob/master/tests/snmpsim/qnap.snmprec
- https://github.com/Checkmk/checkmk/blob/master/cmk/plugins/qnap/lib.py
- https://github.com/fusioninventory/sysobject.ids/issues/24
- https://github.com/glpi-project/glpi-agent/blob/develop/share/sysobject.ids
- https://github.com/centreon/centreon-plugins/blob/master/src/storage/qnap/snmp/mode/hardware.pm
- MIB files in `Q/QNAP/`
