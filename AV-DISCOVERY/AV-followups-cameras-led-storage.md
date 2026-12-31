# Camera, LED, storage, and routing follow-ups

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## Sony HDC camera control units

- PEN: 122, Sony
- Notes: HDCU-3100, HDCU-3170, HDCU-3500, HDCU-5000, and HDCU-5500 manuals say SNMP requires the optional HZCU-SNMP50 license. The web menu can enable SNMP v1 and v2c. The printed read-only community default is `sony`. Up to three trap destinations can be set. The HDC series brochure also names HZCE-SNMP50 for HDCE-TX30 and HDCE-RX30. No public Sony HDC MIB or numeric private OID was found.
- Source: https://alliedbroadcastgroup.com/wp-content/uploads/2022/11/Sony-HDCU-3500-HDCU-5000-and-HDCU-5500-Operation-Manual.pdf
- Source: https://pro.sony/en_GB/products/software-licenses-and-upgrades/hzcu-snmp50
- Source: https://pro.sony/s3/2018/09/22085106/MK20416V2_h1.pdf

## Panasonic AK-UC4000 studio camera

- PEN: 258
- Notes: The AK-UC4000 operating manuals checked describe EASY IP Setup and camera control. Those manuals do not document SNMP or a studio-camera MIB. Panasonic PTZ MIB zips remain standard IETF and Net-SNMP modules only.
- Source: https://pro-av.panasonic.net/manual/pdf/AK-UC4000_4000BGJ.GSJ_full(DVQP1727SA)_E.pdf

## Grass Valley LDX cameras

- PEN: 4947
- Notes: K2 manuals name Grass Valley MIBs `gvg-reg`, `gvg-element`, `gvg-prod`, `gvg-drs`, and `gvg-tcm`, and say the files come from the Grass Valley Developers site. The public product-download page lists LDX camera and XCU base-station packages and says a complete list requires login. LDX camera control documentation checked for this pass uses the XML C2IP gateway, not a published camera MIB. Public copies of the Grass Valley MIB files were not retrieved. GitHub code search for `GVG-REG` returned no file.
- Source: https://wwwapps.grassvalley.com/manuals/k2_summit_v10.1.3/core/x-cc/content/topic/k2/spec/r_MIBK2ClientGrassValleySpec.html
- Source: https://grassvalley.my.site.com/support/s/productdownloads

## Hitachi Kokusai broadcast cameras

- PEN: 3347, KOKUSAI DENKI Electric Inc.
- Notes: Japanese patent publications assigned to Hitachi Kokusai Electric describe an SNMP agent and MIB on a camera control unit or remote-control unit. CU-HD1300 product sheets document TCP/IP control. No public Hitachi Kokusai camera MIB or numeric OID was retrieved.
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## Ikegami OnePack II

- PEN: 15055
- Notes: The OnePack II product page says the frame supports SNMP monitoring and traps. The MIB object ID PDF and the SNMP trap application manual are marked as downloads that require personal-information registration. Catalog and specification PDFs on the same page downloaded without that form. The MIB PDF was not retrieved.
- Source: https://www.ikegami.co.jp/product/detail/21/

## Megapixel HELIOS

- Notes: The HELIOS user guide lists HTTP and HTTPS on ports 80 and 443, SSDP, mDNS, sACN, NMOS, and a REST-like API. SNMP and UDP 161 are not in that port list. OMNIS release notes say OMNIS monitors HELIOS and can poll Netgear switches with SNMP. No Megapixel PEN was found in the IANA enterprise file checked.
- Source: https://megapixelvr.com/downloads/HELIOS%20Processing%20System-User%20Guide.pdf
- Source: https://megapixelvr.com/wp-content/uploads/2023/09/megapixel-omnis-release-notes-v22.10.1.pdf

## Brompton Tessera

- PEN: 56632
- Notes: Rechecked the Tessera IP Control API 3.5.2 and the Tessera user manual. Control uses HTTP port 80 and Telnet port 23. The API publishes `system/serial-number`, `system/processor-type`, and `system/software-version`. Syslog forwarding is documented. SNMP is not listed.
- Source: https://dl.bromptontech.com/tessera/docs/TesseraIPControlAPI3_5_2_r2.pdf

## Colorlight

- PEN: 61314
- Notes: Colorlight developer documentation publishes an HTTP API for sender, receiving-card, module, and multi-function-card data. No Colorlight SNMP MIB was found.
- Source: https://developer.colorlightcloud.com/CLTServer/en/intro.html

## Open Broadcast Systems

- PEN: 40562
- Notes: The DataMiner C Series connector monitors C-100 and C-200 encoders over SNMP port 161. Connector defaults are get community `public` and set community `private`. Those are connector defaults, not confirmed factory defaults. No public MIB or numeric product OID was found.
- Source: https://docs.dataminer.services/connector/doc/Open_Broadcast_Systems_C_Series_Encoder.html

## Imagine Communications Nexio G8

- PEN: 29286, Imagine Communications. Selenio products remain under Harris PEN 290.
- Notes: The Nexio G8 SNMP application note says the server uses SNMP v2 on port 161 for motherboard health. The named MIB files are `PHOENIX.MIB`, `SUPERMICRO-HEALTH-MIB.MIB`, and `SUPERMICRO-SMI.MIB`. Health objects sit under Supermicro PEN 10876, not under 29286. `ftp://ftp.inscriber.com/tech_support/SNMPSupport/` did not complete a listing from this environment. `SUPERMICRO-HEALTH-MIB` and `SUPERMICRO-SMI` are already stored under `S/Supermicro`.
- Source: https://silo.tips/download/nexio-g8-snmp-support

## Quantel

- PEN: 15248
- Notes: A former Quantel engineer described an SNMP module that linked ISA Manager on the Enterprise sQ system to the Windows SNMP agent. No public Quantel MIB or numeric OID was found. oidref shows no published children under 15248.
- Source: https://www.bigsoft.co.uk/work/quantel
- Source: https://oidref.com/1.3.6.1.4.1.15248

## Matrix Switch Corporation

- PEN: 42310
- Notes: The MSC-XDM1000L manual documents the MASCOT ASCII protocol on TCP port 40, the web command tab, RS-232, and RS-485. SNMP is not listed. No public MIB was found.
- Source: https://www.markertek.com/Attachments/Manuals/MatrixSwitch/MSC-XDM1000L-Manual.pdf

## RED Digital Cinema

- PEN: 62131
- Notes: RED camera control and monitoring use RCP or RCP2. RCP2 uses JSON over WebSocket on port 9998. The checked RCP documents do not describe SNMP or a MIB.
- Source: https://www.reddigitalcinema.com/download/rcp2-documentation

## Neat

- PEN: 59650, Neatframe LTD
- Notes: Neat remote-access documentation describes a local web admin page with serial, MAC, and firmware, plus Neat Pulse cloud management. SNMP is not listed.
- Source: https://support.neat.no/article/how-to-enable-remote-access-on-neat/

## PTZOptics

- Notes: Current PTZOptics documentation covers the HTTP API and VISCA over TCP 5678 or UDP 1259, plus Sony VISCA over IP on UDP 52381. SNMP is not listed.
- Source: https://docs.ptzoptics.com/resources/guides/choosing-a-control-protocol/

## Ensemble Designs

- PEN: 19021
- Notes: The Avenue SNMP page lists MIB definition PDFs for modules 4455, 5400/5405, 5600, 7455, and 8500/8400. A fetch of that page returned HTTP 500, and a direct download from this environment failed the TLS handshake. An ASN.1 MIB file was still not found.
- Source: https://ensembledesigns.com/support/avenue-support/avenue-snmp/index.html

## ServiceNow use

Add a private SNMP classifier only when a source published a sysObjectID. For the products above, most sources document a licensed agent, a device-hosted MIB, or a non-SNMP control protocol.
