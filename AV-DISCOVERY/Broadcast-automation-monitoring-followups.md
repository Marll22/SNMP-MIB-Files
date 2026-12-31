# Broadcast automation, playout, and monitoring follow-ups

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are recorded only when a checked source published them. Pull request #14 head `2310d395` was current at the start of this pass. That commit reindexed non-AV OID files and also changes `OID/README.md` and `OID/V/Vizrt/OIDS.csv`, so this branch did not modify those files. PESA and the earlier intercom, router, optical, and facility notes were already on the remote branch in `66772dc9`.

## Viz Mosart SNMP service

- PEN: 27566. IANA lists Vizrt. Viz Engine uses branch `1.3.6.1.4.1.27566.1`. Do not classify a Mosart server from the Viz Engine OID table.
- Notes: The Viz Mosart Administrator Guide 5.19 lists installer `VizMosartSNMPService` and Windows service `MosartSNMPService`. The guide says the service lets SNMP agents such as Nagios and Navigator monitor the Mosart Server suite, and that any SNMP agent with MIB support can use it. The sample configuration prints `Community_String_Read`, `Community_String_Read_Write`, `Manager_IP`, and `SNMP_enable`. The sample leaves the community fields empty. The guide says AV Automation can start about 30 seconds late when the SNMP service is enabled with incorrect connection settings. The checked guide does not print a MIB filename, sysObjectID, or numeric OID. Port 42279 in the same sample configuration belongs to the UDP section, not the SNMP section.
- Source: https://documentation.vizrt.com/viz-mosart-admin-guide-5.19.pdf
- Source: https://docs.vizrt.com/viz-mosart-admin-guide/5.12/Viz_Mosart_Installation_Files.html

## Imagine Communications ADC

- PEN: 29286. IANA lists Imagine Communications. Do not use the Hillstone ADC SNMP MIB, which is a different product.
- Notes: The ADC Device Server and Config Tool v12.24.18 manual says the Selenio driver uses SNMP port 161 and default community `public`. The same manual says an ADC SNMP-Agent client on the automation LAN can detect missing-media error messages and forward them to a remote SNMP manager. The checked manual text does not print an ADC sysObjectID, serial OID, or changeover OID. NUCLEUS SNMP Device Control is a separate Imagine option that loads third-party MIBs and acts as an SNMP manager.
- SNMP versions: the Selenio driver notes name SNMP and do not name v1, v2c, or v3.
- Source: https://manualzz.com/doc/48584083/imagine-communications-adc-v12.24.18-device-server--confi...
- Source: https://manualzz.com/doc/6472429/imagine-communications-nucleus-snmp-device-control-option...

## Grass Valley Morpheus

- Notes: The Morpheus Engineer Manual v4.6 Rev. 2 describes EventStore, device controllers, and scripting. The fetched manual text does not mention SNMP. The Morpheus Playout Information REST API manual describes `PlayoutInformationApi` over HTTP and does not mention SNMP. K2 MIB files and iControl `GSM-MIB` remain the Grass Valley SNMP sources already recorded. No Morpheus sysObjectID was published.
- Source: http://www.manuallib.com/download/named/c4/grass-valley-v4-6-rev-2-user-manual.pdf
- Source: https://manualzz.com/doc/65926136/grass-valley-morpheus-automation-rest-api-owner-s-manual

## EVS Cerebrum and IP Director

- PEN: 5353.
- Notes: The DataMiner EVS Cerebrum connector uses WebSocket port 40007 for control, and it also opens SNMP connections to the primary and secondary Cerebrum servers on port 161. The connector lists default get community `public` and set community `private`. The connector page does not print a Cerebrum sysObjectID or MIB filename. The V2.9 product sheet still describes Cerebrum as a manager of other SNMP devices through license `CRBM-SNMP-Supp`. Classify a Cerebrum server only after a walk returns a private enterprise value.
- IP Director: the DataMiner EVS IP Director connector monitors product status over SNMP port 161 with default communities `public` and `private`, and monitors jobs over SOAP on port 9002. The connector page does not print a sysObjectID or MIB filename. No public IP Director MIB was found.
- Source: https://docs.dataminer.services/connector/doc/EVS_Cerebrum_Technical.html
- Source: https://catalog.dataminer.services/details/4e0f5866-6ec4-47e3-a375-286d76439472

## Triveni Digital GuideBuilder

- PEN: 8716. IANA lists Triveni Digital, Inc.
- Notes: The GuideBuilder broadcast product page lists automatic error-message emails and SNMP traps. The page does not print a MIB filename, community, sysObjectID, or numeric OID. No public Triveni MIB was found.
- Source: https://trivenidigital.com/products/guidebuilder-broadcast.php
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## SkyLark SL NEO

- PEN: no IANA registration under the SkyLark or Skylark name was found.
- Notes: The SL NEO 2.9.53 changelog says the program channel added SNMP variables `PlayStatus` and `NoMediaCount`. The changelog does not print numeric OIDs. The SL NEO Multiscreen product page lists SNMP among alarm notification methods and lists `SNMP (SL NEO Software)` under monitoring. The Multiscreen page also lists a REST API. The ports page checked lists web, REST, RTSP, and XML-RPC ports and does not list UDP 161 or 162. No public SkyLark MIB was found. PacketLight `SL-NE-MIB` under enterprise 4515 is a different product.
- Source: http://wiki.skylark.tv/changelog/slneo_2.9
- Source: https://skylark.tv/products/software-new/monitoring-signal-compliance/sl-neo-multiscreen/
- Source: https://wiki.skylark.tv/manual/services_ports_and_addresses

## BroadStream OASYS

- PEN: no IANA registration under the BroadStream name was found.
- Notes: The OASYS product page says WatchDog can raise an SNMP trap when a fault condition is triggered, and that remote monitoring is available through an HTTP web interface. The page does not print a MIB filename, community, or numeric OID. No public BroadStream MIB was found.
- Source: https://broadstream.com/products/oasys/

## PlayBox AirBox Neo-20

- PEN: 33587. IANA lists PlayBox Technology Ltd.
- Notes: A 19 November 2024 PlayBox Neo release note says AirBox Neo-20 implemented a Windows SNMP service agent. The note does not print a MIB filename, community, or numeric OID. The existing AirBox row remains the earlier AlarmBox and sysUpTime record.
- Source: https://inbroadcast.com/news/playbox-neo-announces-latest-technology-updates

## Tedial Tarsys and System Health Monitor

- PEN: no IANA registration under the Tedial name was found.
- Notes: A 2010 IBC report says Tedial System Health Monitor is based on SNMP and that Tedial solutions include SNMP so application and workflow status can be read. A TV Tech note from the same period says System Health Monitor is compatible with SNMP. Neither source prints a MIB filename or numeric OID. No public Tedial MIB was found.
- Source: https://www.panoramaaudiovisual.com/2010/08/25/tedial-en-primera-linea-internacional-en-gestion-de-procesos-de-produccion/
- Source: https://www.tvtechnology.com/equipment/tedial-to-unveil-enhancements-to-mam-bpm-at-ibc

## Wellav CMP308

- PEN: no Wellav IANA registration was found in the earlier catalog pass.
- Notes: The CMP308-01 sheet lists web management, SNMP centralized management, and SNMP traps. The sheet does not print a MIB filename, community, or numeric OID. The existing Wellav row remains the UMH 160 and DMP900 record.
- Source: https://www.wellav.com/uploadfile/attachment/8b0359d95be46962374150676eeedde6.pdf

## Negative or limited findings

- Mediaproxy LogServer product pages checked describe compliance logging, SCTE-35 monitoring, and a DataMiner API integration. The checked pages do not mention SNMP. No Mediaproxy IANA registration was found.
- PROVYS Sphere pages checked describe API integration and do not mention SNMP. No PROVYS IANA registration was found.
- Annova OpenMedia pages checked describe newsroom integration and do not mention SNMP. No Annova IANA registration was found.
- Dalet Galaxy monitoring remains the existing Icinga Dashboard record. The Dalet ports article checked does not add an SNMP agent for Galaxy.

## ServiceNow use

Do not add SNMP System OID rows for Viz Mosart, ADC, Morpheus, Cerebrum, IP Director, GuideBuilder, SL NEO, OASYS, AirBox Neo-20, Tedial, CMP308, Mediaproxy, PROVYS, or Annova until a walk or a published source records a sysObjectID. For Cerebrum and IP Director, confirm that the live server answers SNMP before creating a classifier. Do not classify a Mosart server from the Viz Engine OID table.
