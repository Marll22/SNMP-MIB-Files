# TEKO Broadcast and ND SatCom

SNMP identification notes for ServiceNow Discovery. Empty OID fields mean the checked source did not publish a numeric OID.

## TEKO Broadcast FM transmitters

- PEN: no TEKO Broadcast registration was found in the IANA enterprise file checked. PEN 5616 is TEKOPS.
- Notes: The FM transmitter page says the web and SNMP option supports SNMP v1/v2c and that TEKO supplies the MIB file. Readable values named there are forward and reflected power, frequency, audio levels, deviation, and alarms. The 2026 WIRED WEB note says the transmitters implement SNMP OIDs for remote control. The PDF text extracted from that note did not include numeric OIDs or a MIB download. No public TEKO MIB file was retrieved.
- Source: https://www.tekobroadcast.com/en/fm-transmitter
- Source: https://www.tekobroadcast.com/css/wired-web-remote-control-tcp-ip-snmp-2026.pdf

## ND SatCom

- PEN: 247, ND SatCom
- SNMP versions: sat-nms driver pages document SNMP on UDP port 161.
- Notes: The TWTA SNMP driver page says the default community is `public` for read-only and read-write. It lists monitored values including forward power, reflected power, helix current, helix voltage, heater current, and temperature, but it does not print numeric OIDs. The RCU and SkyWAN IDU driver pages also document SNMP port 161 and community `public`. The SKYWAN 5G datasheet lists SNMP access for monitoring. No public ND SatCom MIB file was found.
- Source: https://satservicegmbh.de/files/satnms/doc/MNC/drv-manual/device-driver-descriptions-ndsatcom-twta-snmp.html
- Source: https://satservicegmbh.de/files/satnms/doc/MNC/drv-manual/device-driver-descriptions-ndsatcom-rcu-snmp.html
- Source: https://www.ndsatcom.com/gfx/file/shop/skywan/skywan5g/SKYWAN_5G_Datasheet.pdf

## ServiceNow use

Do not invent sysObjectIDs or serial OIDs for TEKO or ND SatCom. Classify these devices only after a walk records the enterprise and identity strings.
