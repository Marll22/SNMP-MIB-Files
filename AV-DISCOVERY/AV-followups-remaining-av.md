# Remaining AV follow-ups

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## TC Electronic DB4 and DB8

- PEN: 18203, TC Electronic A/S
- Notes: DB4 and DB8 operation manuals say multiple units can be monitored with SNMP traps for sync status, overload, silent outputs, and related conditions. The manuals point to the TC Electronic product pages for details. The service manuals page lists a document named `DB SNMP Implementation`. That page did not load from this search host. No public MIB file or numeric OID was retrieved.
- Source: https://www.manualslib.com/manual/1702281/Tc-Electronic-Db4.html
- Source: https://service-tcgroup.tcelectronic.com/manuals.asp
- Source: https://service-tcgroup.tcelectronic.com/db4-db8-mkii-tech-specs.asp

## Aqua Broadcast COBALT

- PEN: 56013, Aqua Broadcast Ltd.
- SNMP versions: COBALT manuals say SNMP v1, v2c, and v3 are supported.
- Notes: The COBALT amplifier manual says the MIB downloads from System > Services with the Download MIB button. The public firmware zip `cobalt_firmware.zip` contains one encrypted image, `aqua-cobalt_prod_1.16.3.swu`, and no MIB file. No public MIB or numeric OID was retrieved.
- Source: https://aquabroadcast.co.uk/files/attachments/9e50550c9d3b3fb08d0865db42618b0a9f700284.pdf
- Source: https://www.aquabroadcast.co.uk/files/attachments/8348811076d919ea32add639b707822b5bd8a83d.pdf
- Source: https://aquabroadcast.co.uk/files/attachments/cobalt_firmware.zip

## Thimeo Stereo Tool and MicroMPX

- PEN: 53021, Thimeo Audio Technology B.V.
- Notes: The MicroMPX manual documents a JSON HTTP interface, not SNMP. A reseller page says the Phantomtronics MicroMPX hardware encoder includes an SNMP server. Stereo Tool beta notes mention an SNMP monitoring tool. No public Thimeo MIB file was found.
- Source: https://download.thimeo.com/MicroMPX_manual.pdf
- Source: https://www.profmbroadcast.com/product/micrompx-hardware-encoder/
- Source: https://forums.stereotool.com/viewtopic.php?t=34898

## ToolsOnAir CORE I/O

- PEN: 65163, ToolsOnAir Broadcast Engineering GmbH
- SNMP versions: CORE I/O documentation says read-only SNMP v1 and v2c.
- Notes: The CORE I/O integrations page downloads `coreio.mib` and a Zabbix template from the running application. just:in and just:play documentation describes a REST API and a TCP/XML protocol. No public `coreio.mib` file was found. A request for `https://toolsonair.com/usermanuals/coreio/coreio.mib` returned the ToolsOnAir home page, not a MIB. GitHub code search for `coreio.mib` returned no file.
- Source: https://toolsonair.com/usermanuals/coreio/snmp.html
- Source: https://toolsonair.com/usermanuals/coreio/integrations-notifications-and-sign-in.html

## Osprey Video Talon

- PEN: 54792, Osprey Video, Inc
- Notes: Talon manuals checked describe web configuration, the BOSS discovery utility, and an HTTP JSON control API. Those manuals do not document SNMP. No Osprey MIB file was found.
- Source: https://www.ospreyvideo.com/_files/ugd/2c643c_c4f22cb5ffac4bea80eafeb9db67c1ad.pdf
- Source: https://www.markertek.com/Attachments/Manuals/Osprey/96-02021-Manual.pdf

## Fohhn Audio

- PEN: 59182, Fohhn Audio AG
- Notes: Fohhn technical documentation describes Fohhn-Net over UDP port 2101 or RS-485, and a text protocol on UDP 2101 or TCP 8374. The checked documents do not describe SNMP. No Fohhn MIB file was found.
- Source: https://www.fohhn.com/sv/download/simulationsdaten-fohhn-net-technical-manual/4792c7edc22e3f496c5138c49395bef2
- Source: https://github.com/Fohhn/pyfohhn

## AEV Broadcast

- PEN: 58425, AEV Broadcast srl
- Notes: The RDS Evo product page lists SNMP for configuration and monitoring. No public AEV MIB file or numeric OID was found.
- Source: https://www.aev.eu/products/coder-rds-stereo/rds-evo/
- Source: https://www.aev.eu/wp-content/uploads/2021/06/RDS-Evo-brochure-eng-2021.pdf

## MEDIA LINKS MD8000

- PEN: 17186, MEDIA LINKS Co., LTD.
- Notes: The MD8000 operational manual lists default SNMP community `medialinks` and default sysName `md8000`. MDX switch datasheets list SNMP v1 and v2c with a private MIB. The public downloads page lists datasheets. No public MEDIA LINKS MIB file was retrieved.
- Source: https://www.manualslib.com/manual/1719803/Media-Links-Md8000-Series.html
- Source: https://medialinks.com/ml-media/datasheets/MDX32C-100G_DataSheet.pdf
- Source: https://medialinks.com/downloads/

## Chromatec

- PEN: 51445, Chromatec Video Products
- Notes: MV-xx and SM-xx manuals say alarms can send SNMP traps. The downloads page lists brochures and manuals. No Chromatec MIB file or numeric OID was found.
- Source: https://www.chromatec.com/support/downloads/
- Source: https://manualzz.com/doc/33156347/chromatec-mv-xx-vip3-multi-viewer-user%E2%80%99s-guide

## Videotec

- PEN: 51439, Videotec S.P.A.
- Notes: Videotec camera pages list SNMP and NTCIP. Pelco, which hosts Videotec updates, says MIB files are on the Pelco updates site. The Pelco support article for Videotec MIB files required a portal page that did not return a file. No Videotec MIB was retrieved.
- Source: https://www.videotec.com/cat/en/markets/oil-and-gas/drilling-rigs/ex-proof-cameras-and-housings/maximus-mvxt
- Source: https://support.pelco.com/s/article/MIB-Files-to-Monitor-Videotec-Cameras-Using-SNMP?language=en_US
- Source: https://www.pelco.com/videotec-updates

## Factum Radioscape

- PEN: 5963, RadioScape Ltd.
- SNMP versions: MultiMonitor and MultiMuxa pages say SNMP v1 and v2c traps.
- Notes: The pages say the software uses Factum Radioscape's own SNMP agent. No public MIB file or numeric OID was found.
- Source: https://factumradioscape.com/multimonitor
- Source: https://factumradioscape.com/datasheets/multimonitor_data_sheet.pdf
- Source: https://factumradioscape.com/multimuxa

## Martin Audio and Adamson

- Notes: Martin Audio iK42 and DX4.0 guides document Vu-Net and the Tipi TCP protocol on port 51456. Adamson CS-series material documents ArrayIntelligence monitoring. The checked sources do not document SNMP. No MIB file was found.
- Source: https://martin-audio.com/downloads/userguides/iK42_User_Guide_en.pdf
- Source: https://martin-audio.com/downloads/userguides/DX4.0-User-Guide.pdf
- Source: https://adamson.ai/products/loudspeakers/cs-series/cs7

## Yellowtec Intellimix

- Notes: The Intellimix Wizard guide documents Ember+ on TCP port 9000 and a DHD protocol. The checked guide does not document SNMP. No Yellowtec MIB file was found.
- Source: https://www.yellowtec.com/fileadmin/Intellimix/IMX2_Getting_Started_with_Wizard_V4.pdf

## 25-Seven Systems

- PEN: 40395, 25-Seven Systems
- Notes: PDM documentation describes a web interface and firmware updates. No public 25-Seven MIB file was found.
- Source: https://docs.telosalliance.com/docs/updating-your-25-seven-pdm-to-version-2510-1
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## Zenitel

- PEN: 26122, Zenitel Norway AS. The wiki labels this enterprise `stentofon`.
- Firmware OID: IP stations use `softwareVersion` `1.3.6.1.4.1.26122.2.1.1`. Exigo devices use `infoPackageVersion` `1.3.6.1.4.1.26122.3.1.1`.
- Model OID: Exigo `infoModelType` `1.3.6.1.4.1.26122.3.1.2`.
- Other useful OIDs: AlphaCom node state `1.3.6.1.4.1.26122.1.1.1`. AlphaCom traps include `1.3.6.1.4.1.26122.1.11.1001`, `.1002`, and `.1003`.
- SNMP versions: AlphaCom wiki says variables are accessed with SNMP v2 and community `public`. IP station wiki says v1 and v2c can be selected.
- Notes: The repository already stores `Z/Zenitel/ALPHACOM-MIB.mib` and `Z/Zenitel/VS-DEVICE-MIB.mib`, matching the LibreNMS copies. UDP 161 must be opened in the AlphaCom filter settings before polling. The wiki says an earlier AlphaCom MIB used enterprise 9362.
- Source: https://wiki.zenitel.com/wiki/SNMP_in_AlphaCom_XE
- Source: https://wiki.zenitel.com/wiki/SNMP_in_IP_Stations
- Source: https://exigo.zenitel.com/wiki/SNMP_Device_MIB
- Source: `Z/Zenitel/VS-DEVICE-MIB.mib`

## Orban

- PEN: 41877
- Notes: A later listing of `ftp://ftp.orban.com/Optimod SNMP MIB files` succeeded once and showed directories `orban5500`, `orban5518`, `orban5700`, `orban6300`, `orban6585`, `orban8500s`, `orban8600`, `orban8600s`, `orban8685`, `orban8700`, and `orban9400`. Later data connections from this host returned FTP 425 Bad IP connecting, so the MIB files were not downloaded. Existing 8700 OIDs remain in `OID/O/Orban/OIDS.csv`.
- Source: ftp://ftp.orban.com/
