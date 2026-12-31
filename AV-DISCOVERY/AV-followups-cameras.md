# Camera follow-ups

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources. Empty fields mean the checked source did not publish that value.

## Arecont Vision

- PEN: 49984
- Notes: The Costar AV02CMB-100 manual shows SNMP v2c with community `public`, SNMP v3, traps, and a Download MIB button. IDIS Americas says Arecont Mega series cameras do not support SNMP traps. A public MIB file was not retrieved.
- Source: https://www.notice-facile.com/en/manual/2773607/arecont+vision+costar-av02cmb-100
- Source: https://support.idisamericas.com/hc/en-us/articles/28683139831955-Do-Arecont-Vision-Mega-series-cameras-support-SNMP-traps

## Milesight

- PEN: not found in the IANA file checked
- Notes: The NDAA camera manual documents SNMP v1, v2c, and v3 on port 161. Default read community is `public` and write community is `private`. A reboot is required after saving SNMP settings. Numeric camera OIDs were not published. Milesight router documentation uses PEN 50234 and a device-hosted MIB; that router tree was not treated as the camera agent.
- Source: https://resource.milesight.com/milesight/security/document/user-manual/ipc/milesight-network-camera-user-manual.pdf

## IDIS

- PEN: 36493
- Notes: The RISE MIB article says cameras expose `cameraObjects` and that MIB files are attached to the article. The attachment download was blocked by a Cloudflare challenge. Example community is `public`. Port notes list SNMP 161 and traps 162.
- Source: https://support.idisamericas.com/hc/en-us/articles/28899326866835-RISE-How-to-test-MIB-s
- Source: https://support.idisamericas.com/hc/en-us/articles/28940951384979-Network-Ports-Requirements

## GeoVision

- PEN: not found in the IANA file checked
- Notes: FAQ GV3-08-09-c says GV-IPCAM H.264 firmware V1.03 or later supports sysDescr, sysObjectID, sysUpTime, sysContact, sysName, sysLocation, and sysORLastChange. Later camera manuals document SNMPv2 and SNMPv3. The LPR manual shows default community `public`.
- Source: http://pd.geovision.tw/faq/IPCamera/Supported_SNMP_Commands.pdf

## FLIR

- PEN: 34674
- Notes: The Ariel CB-3102 guide documents SNMP v1, v2c, and v3, default communities public and private, and a Download MIB control. The specification table says SNMPv1/v2c/v3 MIB-II. The FC-Series AI guide says SNMP is disabled by default. FLIR says the G300a has no SNMP interface. A public camera MIB file was not retrieved. The FH-Series R and Elara DX guides say SNMP is disabled by default and print default read community public, write community private, and trap community public.
- Source: https://flir.netx.net/file/asset/12367/original/attachment
- Source: https://www.flir.com/support-center/instruments2/does-the-flir-g300a-have-an-snmp-interface-for-receiving-health-information-from-the-camera/
- Source: https://www.tester.co.uk/files/get/download/id/12267/flir-fh-series-r-multispectral-fixed-camera-user-manual.pdf
- Source: https://www.pass-thermal.co.uk/files/get/download/id/12254/flir-elara-dx-series-multispectral-ptz-security-camera-user-manual.pdf

## Sony network cameras

- PEN: 122
- sysObjectID: `1.3.6.1.4.1.122.8501`
- Notes: SNC manuals say the camera reads MIB-2 objects and sends coldStart and authentication-failure traps. CGI inquiry returns sysDescr as the model name. Default read community is `public`. A private camera MIB is obtained from a Sony sales office. Projector notes remain in `Sony.md`.
- Source: https://www.sony.com/electronics/support/res/manuals/4199/b3745793957606ad9e40e6e3f18ad27f/41992701M.pdf

## ACTi

- PEN: 34799
- Notes: The knowledge base says ACM and TCM cameras support SNMP v1, v2, and v3 and MIB-II as defined by RFC 1213. Default read community is `public` and write community is `write`. The firmware manual says system description includes model name and firmware version. No private OID was listed.
- Source: http://download.acti.com/?id=544

## Honeywell

- PEN: 20998 is Honeywell International Inc. The camera guides checked do not state that the camera agent uses that PEN.
- Notes: Performance, 30-series, and 60-series camera guides document SNMP v1, v2c, and v3 on port 161, with default read community `public` and write community `write`. The Japanese 35-series NVR guide says the matching MIB is obtained from technical support. HHMSAGENT-MIB uses PEN 3854 and is an industrial gateway MIB.
- Source: https://hbtmkto.honeywell.com/rs/127-UCB-316/images/800-22299-C_Performance%20Series%20IP%20Camera%20User%20Guide.pdf
