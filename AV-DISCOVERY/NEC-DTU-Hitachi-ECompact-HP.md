# NEC DTU-52 and Hitachi Kokusai E-Compact HP transmitter notes

SNMP identification notes for ServiceNow Discovery. No new MIB file was retrieved in this pass.

## NEC DTU-52 transmitters

- PEN: 119, NEC Corporation.
- Notes: The DTU-52 series brochure says the transmitter includes a web server and an SNMP agent for remote monitoring and control. The brochure does not publish a sysObjectID, serial OID, or MIB filename. The existing NEC row covers UNIVERGE voice platforms and does not record a DTU transmitter sysObjectID.
- Source: https://kipdf.com/dtu-52-series-high-power-digital-tv-transmitter_5ad8feaa7f8b9af57f8b45cc.html

## Hitachi Kokusai E-Compact HP

- PEN: 3347, KOKUSAI DENKI Electric Inc. The existing Comark row already records E-Compact transmitters and the CMLinearMIB.zip download from the transmitter web UI.
- Notes: The E-Compact High-Power operation manual lists web server and SNMP telemetry on the CM8001 controller. The manual pages checked in this pass do not print numeric OIDs.
- Source: https://fccid.io/m/a400e7d9210bbe82588bad8a91e3680b3c7efda139144bdd62dee28749199928.pdf

## ServiceNow use

Classify NEC DTU-52 transmitters only after a walk confirms the live sysObjectID. The brochure confirms an SNMP agent and does not publish identity OIDs. For Hitachi Kokusai E-Compact HP transmitters, use the existing Comark and Hitachi Kokusai rows and confirm the MIB on the transmitter web UI.
