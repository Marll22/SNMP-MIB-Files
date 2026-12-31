# Dantel, KV2 Audio, LDA Audio Tech, and Phantomtronics

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources and from MIB objects already in this repository.

## Dantel WebMon Edge-Matrix

- PEN: 994
- Notes: The repository already contains `D/Dantel/WEBMON-EDGE-MATRIX-MIB.mib`, last updated 2015-08-04. LibreNMS lists the same module under PEN 994 and polls 57 objects. Netdata documents traps `analogEventTrap`, `digitalEventTrap`, `remoteDeviceEventTrap`, and `faultTrap`. A LibreNMS copy downloaded in this pass has the same last-updated value. The repository file is 43 bytes larger, so it was kept.
- Source: https://mibs.librenms.org/vendors/dantel-inc/
- Source: https://www.netdata.cloud/integrations/network-performance-monitoring/snmp-traps/dantel-inc-snmp-traps/
- Source: `D/Dantel/WEBMON-EDGE-MATRIX-MIB.mib`

## Dantel PointMaster

- PEN: 994
- Notes: Grass Valley iControl lists plug-in `SNMP — Dantel PointMaster 5.00`, order `IC-SNMP-218`. The PointMaster Eagle brochure says the product supports SNMP v1, v2, and v3. No PointMaster MIB filename or numeric OID was printed. Do not apply WebMon Edge-Matrix OIDs to PointMaster unless a walk shows that tree.
- Source: https://www.dantel.com/wp-content/uploads/2015/09/PointMaster-Eagle-Brochure-082415-final.docx.pdf

## KV2 Audio D Series amplifiers

- PEN: 53835
- Notes: KV2 documents SNMPv2 on D Series amplifiers including ESP2000D, ESR2600D, ESR2800D, ESR3000D, SL3000D, VHD3200D, and VHD7000D. Diagnostics named by KV2 include heatsink temperature, mains voltage, output voltage and current, and limiter activity. No public MIB file or numeric OID list was found.
- Source: https://www.kv2audio.com/kv2-introduces-control-a-diagnostics-tool.html
- Source: https://audioxpress.com/news/kv2-audio-unveils-d-series-amplifiers-with-onboard-control-diagnostics

## LDA Audio Tech

- PEN: 49901
- Notes: The LDA catalogue lists SNMP supervision. The EN 54 network switch EQ-242910 lists SNMP v1/v2c/v3, standard MIB, and private MIB. No public LDA MIB file was found.
- Source: https://lda-audiotech.com/en/productos-lda/network-switch-en54-eq-242910/
- Source: https://lda-audiotech.com/docs/brochures/LDA-General-Catalog.pdf

## Phantomtronics MicroMPX

- PEN: no Phantomtronics IANA enterprise number was found. Thimeo Audio Technology B.V. holds PEN 53021.
- Notes: Phantomtronics MicroMPX encoder and decoder pages list a built-in SNMP server for remote monitoring. No public MIB or OID list was found.
- Source: https://micrompx.nl/
- Source: https://phantomtronics.wixsite.com/micrompx/products-1

## ServiceNow use

Use the existing Dantel MIB objects for WebMon discovery. For KV2, LDA, and Phantomtronics, record SNMP support and do not invent private OIDs.

## WebMon identity objects

- MAC OID: `systemGeneralMacAddress` `1.3.6.1.4.1.994.3.4.7.1.54`, instance `.0`
- Model OID: `systemGeneralProductType` `1.3.6.1.4.1.994.3.4.7.1.70`, instance `.0`
- sysObjectID: a LibreNMS simulator recording stores `1.3.6.1.4.1.994.3.4`. Confirm a live walk before using that value.
- Source: D/Dantel/WEBMON-EDGE-MATRIX-MIB.mib
