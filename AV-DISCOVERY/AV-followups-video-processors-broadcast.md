# Video processors, AVoIP, storage, and broadcast follow-ups

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source.

## Analog Way Ascender / LiveCore

- PEN: 60391
- The LiveCore user manual for ASC4806, ASC3204, ASC1602 and related units documents Web RCS plus TCP or UDP ASCII control. It does not list SNMP.
- Midra 4K SNMP remains documented in `Analog-Way.md`.
- Source: https://paris.novelty.fr/wp-content/uploads/downloaded/downloads/materiel_manuels/analog-way_ascender16_livecore-unit-user-manual-uk.pdf

## Barco Event Master

- PEN: 7312 is BARCO Control Rooms. ClickShare identification remains in `Barco.md`.
- The Event Master remote-control guide documents ASCII and JSON-RPC. It does not publish an Event Master SNMP MIB or sysObjectID.
- Source: https://www.barco.com/manuals/R5919184/index.html

## Christie Spyder

- PEN: 25766
- No public Spyder MIB or Spyder sysObjectID was found. Christie projector identification remains in `Christie.md`. Christie Velvet LED MIBs are tracked in pull request #14.
- Source: https://www.iana.org/assignments/enterprise-numbers/

## tvONE CORIOmaster and CALICO PRO

- PEN: 63283
- The CORIOmaster API documents REST, WebSocket, and CLI on TCP 10001. SNMP is not listed in that command guide.
- CALICO PRO firmware v1.3.0.8 release notes add SNMP support. The CALICO PRO user guide says SNMP is read-only, uses a community string, and that Settings > System Services > SNMP downloads the MIB from the unit. The command guide shows default community `public`, agent port 161, and manager port 162. SNMP is disabled by default. No public CALICO MIB file was found.
- Source: https://api.tvone.com/products/c3-series/c3-5xx/index.html
- Source: https://help.tvone.com/products/c7-series/calicopro/Resources/Multimedia/CALICO%20PRO%20User%20Guide%20v1.5.1%20US.pdf
- Source: https://api.tvone.com/products/c7-series/c7-pro-2200/tvONE%20CALICO%20PRO%20C7-PRO-2200%20Commands_current.pdf
- Source: https://support.tvone.com/hc/en-us/article_attachments/31591615697042

## RGBlink

- No RGBlink name was found in the IANA enterprise registry checked on 2026-12-31.
- Venus and mini documentation checked describes XPOSE or a proprietary API. SNMP was not listed.
- The H Series SNMP spreadsheet found during this search is a NovaStar document. Its workbook path names NovaStar, and those OIDs are already indexed under NovaStar.
- Source: https://www.rgblink.com/downloads-proAV.html

## Crestron DM NVX and DM NAX

- PEN: 3212
- The DM NVX security guide says the devices support SNMP v2c and v3 on UDP 161, with traps on UDP 162. SNMP managers are added with `snmpmanager`, and access is set with `snmpaccess`. The guide does not publish a DM NVX sysObjectID or a private MIB file.
- Crestron enterprise MIBs already in `C/Crestron/` remain the control-processor modules.
- Source: https://www.crestron.com/getmedia/30a90f0f-e6d6-4fd5-b1ac-0ea83f13ba81/mg_sr_dm-nvx-systems

## Extron NAV

- PEN: 18026
- The NAV ports-and-protocols guide lists encoder and NAVigator services. UDP 161 and SNMP are not in that list.
- The only Extron sysObjectID already recorded is DXP 88 HD 4K `1.3.6.1.4.1.18026.1.2.5`.
- Source: https://media.extron.com/public/download/files/userman/68-3596-01F-NetworkPorts-Protocols-and-License.pdf

## Lightware Taurus correction

- The UCX series user manual names `.1.3.6.1.4.1.66014.1.1.2` as `serialNumber`, not as a model OID. Device label is `.1.1.1`, CPU temperature `.1.1.3`, and health status `.1.1.4`.
- Source: https://assets.prod.pim.lightware.com/assets/File-Downloads/Guides-and-Manuals/User-Manual/UCX_series_UserManual.pdf

## Avid NEXIS

- PEN: 526
- The administration guide says the MIB downloads from System > Settings > SNMP, SNMP is read-only, and the default community is `public`.
- A published NEXIS walk shows sysDescr beginning with Linux, sysObjectID `1.3.6.1.4.1.8072.3.2.10`, product name `1.3.6.1.4.1.526.20.1.1.0`, and version `1.3.6.1.4.1.526.20.1.2.0`. The walk says the generic net-snmp sysObjectID is not a NEXIS classifier.
- The public MIB file was not retrieved. OID rows already exist in `OID/A/Avid/OIDS.csv`.
- Source: https://resources.avid.com/SupportFiles/attach/AvidNEXIS/AvidNEXIS_2025_10_0_Administration_Guide.pdf
- Source: https://kb.avid.com/pkb/sfc/servlet.shepherd/document/download/0696e00000SgmtKAAR?operationContext=S1

## EVS Broadcast

- PEN: 5353
- XNet Monitor manuals say EVS servers expose status through SNMP and that the MIB is defined on each server. The download area requires a customer login. No public MIB file was retrieved.
- Existing web-documented OIDs are in `OID/E/EVS Broadcast Equipment/OIDS.csv`, including operational status `1.3.6.1.4.1.5353.2.2.1.1.1.6.1`.
- Source: https://manualzz.com/doc/6802939/evs-xnet-web-monitor-snmp-monitoring-user-manual
- Source: https://download.evs.com/

## Videotek

- PEN: 10039
- The DataMiner connector for Videotek VSG-4TSG uses SNMPv2 on port 161. It lists default communities `Vsg4TsgAdmin`, `Vsg4TsgSystem`, and `Vsg4TsgUser`. No public Videotek MIB or sysObjectID was found.
- Source: https://docs.dataminer.services/connector/doc/Imagine_Communications_Videotek_VSG-4TSG.html

## RGB Spectrum

- PEN: 49379
- No public MIB or sysObjectID was found in this pass.
- Source: https://www.iana.org/assignments/enterprise-numbers/
