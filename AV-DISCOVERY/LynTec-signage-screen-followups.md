# LynTec, signage, lighting, and screen follow-ups

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are recorded only when a checked source published them. Pull request #14 head `bcfbd648` was unchanged during this pass.

## LynTec RPC and KIN

- PEN: 40891. IANA lists RDC, Inc. dba LynTec.
- Notes: The RPC series page lists native control over DMX, sACN, IP (HTTP and Telnet), and RS-232, with optional BACnet. The RPC instruction bulletin prints HTTP GET examples such as `GET /p2.rpc?IPB002=1` and a status query `GET /p2.rpc`. The checked RPC pages do not mention SNMP. The KIN 1000 page says remote SNMP monitoring uses an optional external SNMP card on the RS-232 port. That page does not publish a MIB filename or numeric OID. Juice Goose iP15 SNMP units remain under PEN 47857.
- Source: https://lyntec.com/series/rpc/
- Source: https://lyntec.com/wp-content/uploads/pdfs/139-0498-02b_RPC_instructons.pdf
- Source: https://lyntec.com/product/kin-1000-rack-mount-ups/

## Factum Radioscape enrichment

- PEN: 5963. IANA lists RadioScape Ltd. The existing identification row already records SNMP v1 and v2c traps.
- Notes: The MultiMonitor data sheet says each listed EDI, ETI, and service alarm has an SNMP v1/v2c trap. It recommends separate networks for management traffic, including HTTPS and SNMP, and data traffic. The data sheet does not print numeric OIDs or a MIB filename.
- Source: https://factumradioscape.com/datasheets/multimonitor_data_sheet.pdf

## Navori, Owl Labs, and Xibo

- Navori QL: monitoring is in the QL Manager window. Player screen status uses RS-232, HDMI-CEC, or SoC display feedback. Navori publishes a REST API for player and screen status. The checked pages do not publish a Navori MIB. A support-manual process list includes the Windows `snmp.exe` service; that is the host SNMP service, not a Navori enterprise agent.
- Owl Labs: Meeting Owl management uses the Meeting Owl app and The Nest. The developer portal offers a REST API for device inventory, status, and settings. The checked pages do not mention SNMP. No Owl Labs PEN was found.
- Xibo: community answers say network monitoring is handled by external tools such as Nagios. The checked pages do not publish a Xibo MIB. No Xibo PEN was found.

## Altman Genesis, TW AUDiO, Mogami, Grandview, and Vutec

- Altman Genesis: the operator manual documents DMX512, Art-Net, sACN, and OSC remote triggers. The checked manual text does not mention SNMP. No Altman Lighting PEN was found.
- TW AUDiO: VERA products checked are loudspeakers. TW AUDiO documents Powersoft Armonía for amplifier control. Do not classify TW AUDiO cabinets from Powersoft OIDs unless a walk shows the amplifier.
- Mogami: the catalog lists patch, microphone, snake, speaker, video, and digital interface cables. No Mogami PEN or MIB was found.
- Grandview: the GRIP IP Smart Screen manual prints RS-232 at 2400 8N1 and hex up, stop, and down codes. Third-party notes describe HTTP paths `/Open.js`, `/Close.js`, `/Stop.js`, and `/GetDevInfoList.js`, with factory IP `192.168.1.2`. The checked pages do not mention SNMP.
- Vutec: the control-devices page lists IR, RF, low voltage, relay trigger, RS-232 kit `01-SIK232`, and IP kit `01-SIKIP`. The checked page does not mention SNMP.

## ServiceNow use

Do not add SNMP System OID rows for LynTec RPC, Navori, Owl Labs, Xibo, Altman Genesis, TW AUDiO, Mogami, Grandview, or Vutec from this catalog. For LynTec KIN, classify only after a walk of the installed SNMP card returns a sysObjectID. Keep Factum Radioscape traps under PEN 5963 and do not invent trap OIDs.
