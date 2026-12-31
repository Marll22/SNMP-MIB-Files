# Hytera, Redline, Proxim, Profline, and LightPointe

SNMP identification notes for ServiceNow Discovery.

## Hytera repeaters

- PEN: 40297, Hytera Communications Co.,Ltd.
- sysObjectID: LibreNMS detection matches `1.3.6.1.4.1.26381`. IANA assigns 26381 to lwIP, not to Hytera. Classify Hytera from the private objects below, not from 26381 alone.
- Model OID: `rptModelName` `1.3.6.1.4.1.40297.1.2.4.1`
- Serial OID: `rptSerialNo` `1.3.6.1.4.1.40297.1.2.4.5`
- Firmware OID: `rptFirmwareVersion` `1.3.6.1.4.1.40297.1.2.4.3`
- SNMP versions: the stored MIB header says the MIB is for SNMPv1 management
- Notes: Repository already stores `H/Hytera/HYTERA-REPEATER-MIB.mib` and `OID/H/Hytera/OIDS.csv`. The MIB header says read and write communities are both `public`. A public RD985 example uses community `public`.
- Source: H/Hytera/HYTERA-REPEATER-MIB.mib
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/hytera.yaml
- Source: https://gist.github.com/dennisheitmann/a9bb2937545aa46e3fbbfcc50484b53c

## Redline Communications

- PEN: 10728
- Serial OID: `redlineSystemSerialNumber` `1.3.6.1.4.1.10728.2.1.1.1.1`
- Notes: Repository already stores the Redline MIB set under `R/Redline Communications`. A SolarWinds note says AN80i sysObjectID ends in `1.3.6.1.4.1.10728.1.15` or `.1.16`.
- Source: OID/R/Redline Communications/OIDS.csv
- Source: https://thwack.solarwinds.com/kb/articles/59-redline-radio-an80i

## Proxim Wireless

- PEN: 841, Proxim Wireless. Older Tsunami MP.11 units also use Agere enterprise 11898.
- sysObjectID: LibreNMS detection matches `1.3.6.1.4.1.11898.2.4.9`
- Serial OID: `sysInvMgmtCompSerialNumber` `1.3.6.1.4.1.841.1.1.2.1.2.1.1.2`
- Notes: The stored `PROXIM-MIB` is under `H/HP/PROXIM-MIB.mib` and is indexed in `OID/H/HP/OIDS.csv`. Tsunami 800/8000 manuals say the enterprise MIB is `PXM-SNMP.mib` and that serial may also appear in sysDescr on older MP.11 units.
- Source: OID/H/HP/OIDS.csv
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/proxim.yaml

## Profline SFD

- PEN: 21222, Profline BV
- sysObjectID: LibreNMS detection matches `1.3.6.1.4.1.21222.1.4`
- Serial OID: `sfdIdnSerialNumber` `1.3.6.1.4.1.21222.1.4.1.1.2`
- Firmware OID: `sfdIdnFirmwareVersion` `1.3.6.1.4.1.21222.1.4.1.1.3.1.3`, instances `.1` and `.2`
- Model OID: LibreNMS reads hardware from `sfdIdnOptions`
- Notes: Repository already stores `P/Profline/PROFLINE-SFD-MIB.mib`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/profline-sfd.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/profline-sfd.yaml

## LightPointe

- PEN: 9256, LightPointe Communications
- Serial OID: FlightStrata `strataSysID` `1.3.6.1.4.1.9256.13.1.2.1.6`. FlightTransport 155 `link155SysID` `1.3.6.1.4.1.9256.10.1.2.1.6`. FlightTransport 52 `link52SysID` `1.3.6.1.4.1.9256.11.1.2.1.6`. FlightManager proxy `proxyAgentSerialNumber` `1.3.6.1.4.1.9256.30000.1.2.1.6`.
- Model OID: FlightManager proxy `proxyAgentDeviceDescription` `1.3.6.1.4.1.9256.30000.1.2.1.11`
- Notes: Public SMIv1 files are published at `https://ftp.desync.com/pub/files/LightPointe/LIGHTPOINTE-MIB/`. `smilint -l 3` reported no errors, but the product modules import `LIGHTPOINTE-MIB` while the published root file is named `LightPointe.MIB`, and `mibdump` did not compile the set. The MIB files were not committed. Numeric OIDs were resolved with `snmptranslate` after the files were renamed to their module names. FlightTransport 20, 622, 1250, 1420, and 2500 modules in that directory do not define a serial object.
- Source: https://ftp.desync.com/pub/files/LightPointe/LIGHTPOINTE-MIB/
- Source: OID/L/LightPointe/OIDS.csv

## fSONA and CableFree

- fSONA Communications PEN 13404. SONAbeam datasheets list an embedded SNMPv1 agent. No public MIB or product OID was found.
- CableFree, Wireless Excellence. RadioOS SNMP documentation uses enterprise `1.3.6.1.4.1.14988`, the MikroTik enterprise number. No separate CableFree PEN was used in the sources checked.
- Source: http://fsona.com/product.php?sec=52m
- Source: http://www.cablefree.net/support/radio/software/index.php/Manual:SNMP

## ServiceNow use

Read Hytera model, serial, and firmware from the `1.3.6.1.4.1.40297` objects. Do not classify a device as Hytera only because sysObjectID is `1.3.6.1.4.1.26381`. Use the stored serial objects for Redline, Proxim, and Profline. For LightPointe, use the indexed serial columns after a walk confirms the product branch.
