# Evertz EMR SNMP defaults, NV8500 SNMP recheck, Lawo mc256 Ember+, and K2 RAID page still blocked

SNMP identification notes for ServiceNow Discovery. Pull request #14 head `3c475f9b` was current before this commit. This commit does not change PR #14 files, Grass Valley MIB files, Harris MIB files, or `OID/README.md`.

## Evertz EMR-32x32-3G and EMR-64x64-3G

- PEN: 6827.
- The EMR-32x32-3G user manual version 1.3, November 2023, says the factory default IP address of the router is `192.168.245.17`.
- The same manual SNMP Setup table says Get/Set version is SNMPv1 or SNMPv3, and trap version is SNMPv1 or SNMPv3. SNMPv1 read community default is `public`. SNMPv1 read/write community default is `private`. Trap setup adds, removes, or modifies trap IP addresses. SNMPv3 has user settings and trap settings.
- The EMR-64x64-3G manual version 1.3 prints the same SNMPv1 community defaults.
- Numeric OIDs were not printed. The manuals say monitored data is available through VistaLINK SNMP.
- Source: https://evertz.com/resources/manuals/?id=707
- Source: https://evertz.com/resources/manuals/?id=708

## NVISION 8500 series

- PEN: 14906 is NVISION, INC. Miranda and Grass Valley notes also use PEN 3872 and PEN 4947. Confirm the enterprise with a walk.
- The NV8500 Series User's Guide UG0034-09 extracted ManualsLib text does not mention SNMP. The manualsdir NV8500 v3.5 configuration page describes MRC, NV9000-SE, and iControl-Solo, and does not mention SNMP. Do not invent an NV8500 community or sysObjectID from a generic SNMP article.
- Source: https://www.manualslib.com/manual/937182/Grass-Valley-Nv8500-Series.html
- Source: https://www.manualsdir.com/manuals/796600/grass-valley-nv8500-series-v35.html?page=151

## Lawo mc256

- PEN: 14859.
- The mc256 product overview says external TCP/IP protocols are Ember+, RTP-MIDI, and OASIS. The fetched overview does not mention SNMP.
- The mc256 MKIII installation and service guide extracted text does not mention SNMP.
- Source: https://docs.lawo.com/audio-production-mc-mixing-consoles/mc56/mc56-product-overview
- Source: https://docs.lawo.com/files/100213203/108238490/1/1722253956000/mc%C2%B256+MKIII+Installation+and+Service+Guide+V1.0_3.pdf

## K2 RAID community page

- PEN: 4947.
- Direct fetch and curl of the K2 Summit 9.8.4 RAID SNMP settings page still return HTTP 403. A search snippet quotes a default community of `public`, but that page was not retrieved, so the community default is still not recorded.
- Source: https://wwwapps.grassvalley.com/manuals/k2_summit_v9.8.4/core/x-cc/content/topic/k2/san/t_StorageUtility01_Basic_ConfigureRAIDNetworkAndSNMP.html
