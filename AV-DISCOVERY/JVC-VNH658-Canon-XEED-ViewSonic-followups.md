# JVC VN-H658 SNMP defaults, Canon XEED and LV-8320 communities, ViewSonic PJL6233, Planar UltraRes, and projector rechecks

SNMP identification notes for ServiceNow Discovery. Pull request #14 head `d5d4163e` was current before this commit. That branch indexed 3Com PathBuilder and Powertek objects and updated `OID/README.md`. This commit does not change those files, Planar MIB or OID files, NovaStar OID files, or `OID/README.md`.

## JVC VN-H658 and VN-H658WP

- PEN: 46861.
- The VN-H658/VN-H658WP setting manual B5A-4228-00 says a leading R marks the factory value. SNMP factory setting is OFF. Read community factory value is `public`. Write community factory value is `private`. SNMPv3 read/write security name factory value is `public`. SNMPv3 read-only security name factory value is `private`. Authentication password and privacy key are blank. Heartbeat factory setting is OFF. Heartbeat host is `0.0.0.0`. Heartbeat interval is 60 seconds. The camera can download a MIB file.
- The same manual lists UDP/161 for SNMP remote monitoring. Factory IP address is `192.168.0.2`.
- The online manual page for B5A-4229 dropped the R marks in text extraction. The PDF is the source used for the factory ON/OFF values.
- Do not treat this camera as SNMP-enabled at the factory. Do not use the TK-HD9801 trap OIDs for VN-H658 unless a walk shows that tree.
- Source: https://www32.jvckenwood.com/jvc/system/pro-dl/fls_dl/mn/B5A-4228-00.pdf
- Source: https://manual3.jvckenwood.com/jkpi/manual/security/b5a-4229jp/HDTBSYxiuufmap.php

## Canon XEED and LV-8320

- PEN: 1602.
- The WUX5000 / WUX4000 / WX6000 / SX6000 user and installation manual page 185 lists factory SNMP OFF. Receive community and trap community factory cells are blank. Trap IP address factory value is `0.0.0.0`. SNMP trap checkboxes are off. Community names are 1 to 15 characters.
- The LV-8320 network manual says the projector allows Refer read-only access only. Community name refer default is `public`. Trap community default is `public`. Up to 10 trap addresses can be registered.
- XEED blank communities and LV-8320 `public` defaults are different product families. Do not apply the LV-8320 default to an XEED projector.
- Source: https://www.projectorcentral.com/pdf/projector_manual_7023.pdf
- Source: http://gdlp01.c-wss.com/gds/0/0300005470/01/lv-8320_network_manual_c_en.pdf

## ViewSonic PJL6223 and PJL6233

- The PJL6223/PJL6233 network manual says the projector allows Refer read-only access only. Community name refer default is `public`. Trap community default is `public`. Up to 10 trap addresses can be registered.
- PJ Network Manager in the same manual says the default community name is `public`, and the defined-file note says the default value of ViewSonic network products is `public`.
- The VS13835 manual already indexed on this branch still does not print a factory community. Do not copy the PJL6233 default onto every ViewSonic projector.
- Source: https://www.projectorcentral.com/pdf/projector_manual_6354.pdf

## Planar UltraRes

- PEN: 19125.
- The UltraRes installation guide says SNMP monitoring is available if the SNMP option is enabled in the web browser settings. The MIB file is PLANAR-DISPLAY-MIB.txt. All Planar SNMP objects in that table are read-only, and no traps are used. The default read-only community string for all Planar SNMP objects is `public`.
- The guide names plnrModel, plnrSWPart, plnrSN1, and plnrVersion1 through plnrVersion6. The stored PLANAR-DISPLAY-MIB uses plnrSNValue for the serial column. Confirm the live object name with a walk before writing a serial pattern.
- Source: https://res.cloudinary.com/iwh/image/upload/q_auto,g_center/assets/1/26/UR8450-User-Manual.pdf

## Digital Projection E-Vision, Vivitek, Casio, and InFocus

- The E-Vision 12000i 4K+ / 15000i 4K+ / 22000i 4K+ manual revision D lists LAN control through Projector Controller, a terminal program, or PJ-Link, plus Art-Net and AMX. Default IP is `192.168.0.100`. The fetched manual text does not mention SNMP.
- The Vivitek DH768Z-UST manual page lists SNMP SysLocation, SysName, and SysContact with a maximum of 22 characters. That page does not print a community string.
- A manual-site page labeled Vivitek IB8156-C is a VIVOTEK camera manual. The VIVOTEK IB8156-C / IB8168-C manual lists SNMP v2 and v3 disabled by default, rocommunity `Public`, rwcommunity `Private`, secnamero `Public`, and secnamerw `Private`. Those capitalized strings are camera defaults, not Vivitek projector defaults.
- The Casio XJ-UT352WN / XJ-F211WN / XJ-S400WN network function guide documents web login password `admin` and PJLink. The fetched guide text does not mention SNMP.
- The InFocus IN5100 networking guide says the community name can be up to 64 alphanumeric characters, and a network restart is required after the community name changes. The fetched guide does not print a factory community name.
- Source: https://www.axiondisplays.com/downloads/Digital_Projection_E-Vision_13.5K_16K_24KWU_12K_15K_22K4K+_User+Manual_124-337D_EN.pdf
- Source: https://www.manualsdir.com/manuals/859124/vivitek-4000-lumen-full-hd-ultra-short-throw-projector.html?page=47
- Source: https://www.kamery-ip.com/zalacznik/Instrukcja-obslugi-Vivotek-IB8168-3469.pdf
- Source: https://www.casio.com/content/dam/casio/global/support/manuals/projectors/pdf/007-en/x/XJ-UT352WN_XJ-F211WN_XJ-S400WN_NetworkFunction_EN.pdf
- Source: https://www.manualzz.com/doc/3243414/infocus-in5100-data-projector-networking-guide

## Unilumin-hosted H Series spreadsheet and Watchfire Ignite

- A spreadsheet hosted on a Unilumin download host, titled H Series Video Wall Splicer SNMP Instructions V1.0, lists OIDs under `1.3.6.1.4.1.319.10`. Model is `1.3.6.1.4.1.319.10.10.1.2`, firmware is `.1.3`, serial is `.1.4`, and MAC is `.1.5`. Those objects are already indexed from the NovaStar H Series instructions. The spreadsheet does not name Unilumin as the enterprise owner. Do not create a Unilumin PEN from this file.
- The Watchfire Ignite OP user manual fetched in this pass does not mention SNMP.
- Source: https://en-website001.oss-us-east-1.aliyuncs.com/Specification/H%20Series%20Video%20Wall%20Splicer%20SNMP%20Instructions-V1.0.xlsx
- Source: https://www.milton-wi.gov/AgendaCenter/ViewFile/Item/3965?fileID=2820
