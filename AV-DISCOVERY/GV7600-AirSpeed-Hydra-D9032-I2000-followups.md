# Grass Valley 7600 SPG, AirSpeed, Hydra, D9032, I2000, and Vertigo follow-ups

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are recorded only when a checked source published them. Pull request #14 head `3fbb5c3b` was current before this commit. That branch updates Huawei MIB and OID files and Cisco MIB and OID files, so this branch did not change those files. The HP P2000, Intel SR-Series, AEM100, and earlier PESA notes were already on the remote branch in `92c7f171`.

## Grass Valley 7600 SPG

- PEN: 4947 for Grass Valley USA, LLC. The iControl guide names `Trilogy-MentorXL-MIB` for this product. IANA lists 32161 as Trilogy Communications Ltd. A walk should be checked before classifying a 7600 from PEN 4947 or from PEN 32161.
- Notes: The iControl Supported Device Reference Guide dated 2019-02-07 lists the 7600 SPG, new in iControl 6.20, as a master reference generator. The plug-in name printed in that guide is `SNMP — Grass Valley 7600 Sync Pulse Generator`. The guide names MIBs `HOST-RESOURCES-MIB.mib` and `Trilogy-MentorXL-MIB`. Configurable plug-in defaults printed by the guide are poll interval 10 seconds, retries 0, timeout 5 seconds, read community `public`, and write community `public`. Those are plug-in defaults. The guide names alarm points including genlock input state, GPS 1pps lock, line lock, fan state, and backup power-supply state, and does not print numeric OIDs. No public copy of `Trilogy-MentorXL-MIB` was retrieved. Do not apply the Mentor RG community `trilogy_RG` to the 7600 unless a 7600 source prints that value. Do not apply Trilogy Gemini intercom notes to this sync generator.
- Source: https://device.report/m/0af677b649dd3a66e8e77b59169533bc9df794985ecb6a64a88fdb82715d256c
- Source: https://www.manualsdir.com/manuals/795995/grass-valley-icontrol-supported-devices-v2.html

## Avid AirSpeed 5000

- PEN: 526. IANA lists Avid Technology Inc.
- Notes: Grass Valley iControl lists AirSpeed5000, new in iControl 5.00, with plug-in `SNMP — Avid Airspeed5000`, order `IC-SNMP-221`. The checked iControl pages describe the server and do not print a MIB filename, numeric OID, or community default for that plug-in. The AirSpeed 5000 / 5500 Administrator Guide v3.0.6 and the Setup Guide v3.0 checked in this pass do not mention SNMP. No public AirSpeed MIB was retrieved. Do not classify an AirSpeed server from the NEXIS product-name OID `1.3.6.1.4.1.526.20.1.1.0`.
- Source: https://device.report/m/0af677b649dd3a66e8e77b59169533bc9df794985ecb6a64a88fdb82715d256c
- Source: https://resources.avid.com/SupportFiles/attach/AirSpeed_5000_5500/v3.0/AirSpeed_5000_5500_Admin_Guide_v3.0.6.pdf
- Source: https://resources.avid.com/SupportFiles/attach/AirSpeed_5000_5500/v3.0/AirSpeed_5000_5500_Setup_Guide_v3.0.pdf

## Barco Hydra monitor wall

- PEN: 7312. IANA lists BARCO Control Rooms. PEN 12612 is Barco BCI and is used by the cinema projector notes. PEN 1482 is BarcoNet.
- Notes: Grass Valley iControl lists the Hydra Monitor Wall, new in iControl 4.30, with plug-in `SNMP — BARCO Hydra`, order `IC-SNMP-140`. The checked iControl page does not print a Hydra MIB filename or numeric OID. A 2005 Barco Control Rooms product note says iStudio release 1.8.7 can send iStudio alarms to multiple SNMP managers. That note does not print a community string or numeric OID. No public Hydra MIB was retrieved. Do not classify a Hydra wall from the ClickShare sysObjectID `1.3.6.1.4.1.7312.2468`.
- Source: https://www.manualsdir.com/manuals/795995/grass-valley-icontrol-supported-devices-v2.html?page=14
- Source: https://manuzoid.com/manuals/QgOLd-Barco%20hydra%20Owner%20Manual
- Source: https://www.iana.org/assignments/enterprise-numbers/?q=7312

## Scientific Atlanta / Cisco D9032 and related PowerVu plug-ins

- PEN: 1429. IANA lists Scientific-Atlanta, Inc. The existing PowerVu row already uses this enterprise number.
- Notes: The D9032 user and service manual for software 2.11 says the encoder uses SNMPv2c over UDP, that a MIB file is included in the Scientific Atlanta delivery, and that the COPERNICUS setup must use read community `public` and write community `private`. The manual says those are the only settings that will work. The Cisco D9032 datasheet lists an SNMP management interface. Grass Valley iControl lists `SNMP — Cisco D9032`, order `IC-SNMP-132`, and also lists D9036 `IC-SNMP-177`, D9140 `IC-SNMP-249`, D9190 `IC-SNMP-250`, D9228 `IC-SNMP-171`, D9828 `IC-SNMP-032`, D9854 `IC-SNMP-169`, and D9858 `IC-SNMP-126`. The checked iControl pages do not print numeric OIDs for those plug-ins. A Cisco community post attached `85511-D9022_V021110_MIBs.zip` for a D9022 encoder. That zip was not retrieved in this pass, and it was not treated as a D9032 MIB. No public D9032 MIB file was retrieved. Pull request #14 updates Cisco files, so no Cisco MIB or OID file was added. Do not apply the PowerVu D9850 serial OIDs to a D9032 unless a walk shows that tree.
- Source: https://silo.tips/download/encoder-model-d9032-user-and-service-manual-software-version-211
- Source: https://silo.tips/download/data-sheet-cisco-d9032-encoder
- Source: https://device.report/m/0af677b649dd3a66e8e77b59169533bc9df794985ecb6a64a88fdb82715d256c
- Source: https://community.cisco.com/t5/telepresence-and-video-infrastructure/scientific-atlanta-d9022-encoder-need-mib-files/m-p/1723859

## Huawei iManager I2000 northbound interface

- PEN: 2011. IANA lists HUAWEI Technology Co.,Ltd.
- Other useful OIDs: the stored module `I2000-V2` assigns `iMAP` to `{ enterprises 2011 }` and `iMAPNorthbound` to `1.3.6.1.4.1.2011.2.15.2`. `snmptranslate` resolved `iMAPNorthboundHeartbeatSystemLabel` to `1.3.6.1.4.1.2011.2.15.2.1.2.1.1.1.1`, `iMAPNorthboundHeartbeatPeriod` to `.1.1.1.2`, and `iMAPNorthboundHeartbeatTimeStamp` to `.1.1.1.3`. The stored MIB comment prints the heartbeat notification as `1.3.6.1.4.1.2011.2.15.2.1.2.1.1.1.0`.
- Notes: Grass Valley iControl lists the iManager I2000 NMS System with plug-in `SNMP — Huawei I2000 NMS system`, order `IC-SNMP-228`. The checked iControl page does not print a community default or a serial OID. The repository already stores `H/Huawei/I2000-V1.mib`, `I2000-V2.mib`, `IMAP_NORTHBOUND_MIB-V1.mib`, and `IMAP_NORTHBOUND_MIB-V2.mib`. A later U2000 northbound guide says the default read/write community is `public`. That U2000 statement was not applied to I2000. Pull request #14 updates Huawei files, including `OID/H/Huawei/OIDS.csv`, so those files were not changed. The I2000 agent is a network-management northbound interface, not a video encoder classifier.
- Source: https://device.report/m/0af677b649dd3a66e8e77b59169533bc9df794985ecb6a64a88fdb82715d256c
- Source: H/Huawei/I2000-V2.mib
- Source: https://circitor.fr/Mibs/Html/I2000-V2.php

## Miranda Vertigo XG

- PEN: 3872 is the Miranda enterprise used by the existing iControl notes. The iControl plug-in name includes Supermicro. IANA lists 10876 as Super Micro Computer Inc. IANA lists 21317 as ATEN INTERNATIONAL CO., LTD., so a sensor tree under 21317 is not a Supermicro classifier.
- Notes: The iControl guide lists Vertigo XG, new in iControl 4.40, with plug-in `SNMP — Miranda Vertigo XG (Supermicro)`. The checked Vertigo pages describe the graphics processor and do not print a MIB filename, numeric OID, or community default. The same guide says the separate iTX Supermicro driver uses `SUPERMICROSMI` and `SUPERMICROHEALTH` MIBs. That iTX statement was not applied to Vertigo XG. Stored Supermicro motherboard serial `mbSerialNumber` was not confirmed for Vertigo. Do not classify a Vertigo XG from the Supermicro health tree alone.
- Source: https://device.report/m/0af677b649dd3a66e8e77b59169533bc9df794985ecb6a64a88fdb82715d256c

Classify a D9032 only after a walk confirms the Scientific Atlanta encoder tree, then use the manual community values `public` and `private`. Classify an I2000 northbound agent from the stored heartbeat objects only after confirming the manager is the Huawei NMS, not a managed video device. Do not classify a 7600 SPG, AirSpeed 5000, Hydra wall, or Vertigo XG from a sysObjectID that the checked sources did not print.
