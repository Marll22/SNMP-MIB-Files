# Ashly

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited source.

## AquaControl and FX processors

- PEN: not recorded
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: none found. The Ashly knowledge base lists AquaControl REST API and serial control protocols.
- SNMP versions: not published in the sources checked
- Notes: No SNMP MIB was found in this pass.
- Source: https://ashly.com/knowledge-base/

## Protea amplifiers and ne24.24M

- PEN: not recorded
- Notes: The Ashly Ethernet protocol document defines UDP control for PE Series amplifiers. A reseller page lists TCP/IP, Telnet, and SNMP for the ne24.24M. A Zabbix community article monitored Protea amplifiers with an external script against the Ashly protocol. No Ashly MIB or PEN was found.
- Source: https://ashly.com/wp-content/uploads/2015/08/Ethernet-Communications-v5_3.pdf
- Source: https://www.avgear.com/products/ashly-ne24-24m-logic-16x4-network-protea-dsp-audio-matrix-processor
- Source: https://monitoreverything.net/2020/06/18/monitoring-ashly-protea-amplifiers-with-zabbix/

## FX series serial command

- Serial command: the Ashly FX API documents `GET SYSTEM.DEVICE.SERIAL` on TCP 7621. The published example returns `2122023201X00031`.
- Model and firmware commands: `SYSTEM.DEVICE.MODEL_NAME` and `SYSTEM.DEVICE.FIRMWARE`.
- Notes: No Ashly SNMP serial OID was published in the sources checked.
- Source: https://ashly.com/wp-content/uploads/2023/04/ashly_fx_series_api_protocol.pdf

## ServiceNow use

Do not assume Ashly devices answer SNMP.

## ne8800, ne4800, and ne4400

- Notes: The ne processor operating manual R-10 documents Ethernet, Protea software, and RS-232. The fetched manual text does not mention SNMP.
- Source: https://ashly.com/wp-content/uploads/2018/05/Ne-Processors-R10.pdf
