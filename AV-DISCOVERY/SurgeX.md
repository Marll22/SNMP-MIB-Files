# SurgeX

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources.

## Axess ELITE+

- PEN: 40079, registered to Electronic Systems Protection, Inc.
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: the OpenAVC driver reads a model scalar at `1.3.6.1.4.1.40079.1000.1.5`
- Serial OID: not published in the sources checked
- Firmware OID: the same driver reads a firmware scalar at `1.3.6.1.4.1.40079.1000.1.2`
- MAC OID: not published in the sources checked
- Other useful OIDs: device tree `1.3.6.1.4.1.40079.1000`. Driver scalars include line voltage `.1.10`, current `.1.12`, watts `.1.13`, and temperature `.1.17`. Outlet table `.2.1`, with outlet switch column `.2.1.4`.
- SNMP versions: the Axess ELITE+ manual documents SNMP v1 through v3 on port 161
- Notes: The product page lists an Axess ELITE+ MIB download. Direct retrieval of `axesselite_v10.mib` returned a browser checkpoint or HTTP 404, so the MIB file was not committed. Domotz lists AXESSELITE-MIB in its MIB catalog. The numeric OIDs above are taken from the OpenAVC driver, which cites that MIB. Older Axess ELITE manuals say the MIB is available from SurgeX.
- Source: https://www.ametekesp.com/surgex/axess-elite-plus/axess-elite-plus-120-208v
- Source: https://www.ametekesp.com/-/media/ametekesp/products/surgex/axess-elite-plus/b01-00014_rev-a_axess-elite-plus_user-manual.pdf
- Source: https://github.com/open-avc/openavc-drivers/blob/main/power/surgex_axess_elite_plus.py
- Source: https://help.domotz.com/sensors-alerts-setup/mibs-currently-available-in-domotz/

## ServiceNow use

Use the model and firmware scalars only after a walk confirms the device answers under 40079.1000. Do not add a sysObjectID classifier until a source records the value the device returns.
