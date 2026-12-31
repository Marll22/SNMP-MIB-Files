# Harmonic XOS, Cloud CV, AUDAC, and TRP500 follow-ups

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are recorded only where a checked source published them. Pull request #14 head `37732e4f` was current at the start of this pass. That branch already changes Cobalt Digital, ProTelevision, WISI, Harmonic NSG9000, and Bridge Technologies files, so this commit does not change those files. The Scopus and Thor notes were already on the remote branch in `2fb8d972`.

## Harmonic XOS Advanced Media Processor

- PEN: 1563, Harmonic Lightwaves. The checked XOS guides do not print a product sysObjectID.
- Notes: The XOS Advanced Media Processor quick start guide, software version 1.2.0, 29 April 2021, says trap destinations are configured through the REST API at `https://<management-ip>/doc/api-doc/` with `PUT /notification/v1/recipients`. The same guide says SNMPv2 and SNMPv3 are supported. It sends a single notification trap when a notification appears or disappears, and an optional periodic global synchronization trap. The synchronization period is `syncTrapTimePeriod`, default 60 seconds, and 0 disables the global trap. The SNMPv2 example uses `communityName` `public`. The guide says that value is an example and does not label it as a factory default. The guide says the MIB file `XOS-NOTIFICATIONS.mib` is attached to the PDF. Direct downloads of that PDF and of the Warner Media and AT&T XOS guides returned HTTP 404 in this pass, so the attached MIB was not retrieved. The Warner Media user guide, revision A, 23 December 2021, repeats the same trap procedure and says the MIB is published at the Warner Media documentation page. No numeric trap OID was printed in the extracted guide text.
- Source: https://www.harmonicinc.com/hubfs/hits-documentation/XOS_Advanced_Media_Processor_Quick_Start_Guide_1_2_0.pdf
- Source: https://www.harmonicinc.com/hubfs/warnermedia/Warner_Media_XOS_Advanced_Media_Processor_User_Guide_12_23.pdf

## Cloud Electronics CV and CVA amplifiers

- PEN: 46440, Cloud Electronics Ltd.
- Notes: The CV2500, CV4250, and CV8125 product pages list `CV_SNMP.mib` and `CV_SNMP_ROOT.mib`. The CV series installation guide, issue 12 June 2018, says the amplifiers support SNMP and that the MIB files download from the product page. The same guide says temperature and Protect Mode status can send SNMP traps to the configured trap host. The CVA series guide repeats the SNMP statement for CVA2500, CVA4250, and CVA8125. The product-page links resolve to `/uploads/2022/01/ed3e3eadcdece2f0234dea059260cac2.mib` and `/uploads/2022/01/ba438c6e33ceda3abc3a1c72ae08f65f.mib`. Both URLs returned HTTP 404 in this pass, and the Wayback Machine had no stored copy. The CV series firmware zip `CV_SERIES_Firmware_v1.13.zip` contains the updater and release notes and does not contain a MIB. No numeric OID, community default, or sysObjectID was printed in the checked guides.
- Source: https://cloud.co.uk/product/69/CV2500/
- Source: https://cloud.co.uk/uploads/2024/11/cloud_cv_manual_v1.4-2.pdf
- Source: https://www.cloud.co.uk/uploads/2025/04/cloud-cva_manual_v1.2-1.pdf
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## AUDAC MAIA and RIVEA

- PEN: 64167, AUDAC.
- Notes: AUDAC Touch version 3.1, released 10 November 2026, adds SNMP monitoring for MAIA and RIVEA devices. The RIVEA device-settings page says SNMP can be enabled, that the community string default is `public`, and that access is read-only SNMPv1/v2c. The same page says Contact is reported as `sysContact` and Location is reported as `sysLocation`. The checked pages do not print a private MIB filename, sysObjectID, serial OID, or firmware OID. AUDAC amplifier command manuals describe TCP and UDP ASCII control and do not document SNMP for those amplifiers.
- Source: https://audac.eu/eu/software-updates/d/audac-2022----audac-touch---software-update----version-update-3-1
- Source: https://education.audac.eu/be-en/how-to-tutorials/d/audac-platform/network-control-panels/442-Device/443-device-settings
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## Comtech EF Data TRP500

- PEN: 6247, Comtech EF Data. The stored root module is `C/Comtech EF Data/COMTECHEFDATA.mib`.
- Notes: The TRP500-4450 C-band outdoor amplifier manual names root MIB `FW-0000238`, product MIB `FW-0000236`, and traps MIB `FW-0000237`. The manual says the agent supports SNMPv1 and SNMPv2c. Default communities printed in the manual are read `public`, write `private`, and trap `comtech`. Those MIB files were not retrieved, and the checked page does not print a serial OID or sysObjectID.
- Source: https://www.manualsdir.com/manuals/761496/comtech-ef-data-trp500.html?page=38

## ProTelevision PT3080 telemetry follow-up

- PEN: 18086, ProTelevision Technologies A/S.
- sysObjectID: LibreNMS detection matches `.1.3.6.1.4.1.18086.8`.
- Notes: The LibreNMS ProTelevision support commit polls output RF frequency at `1.3.6.1.4.1.18086.3080.4.2.0` as `pt3080OutputRfFrequency` and on-air transport-stream bitrate at `1.3.6.1.4.1.18086.3080.3.41.0` as `pt3080InputTSHpBitrate`. The existing PT3080 row already records model, serial, and firmware objects. A separate PT8610 sysObjectID was not found. The ProTelevision OID index was left unchanged because pull request #14 already updates that file.
- Source: https://github.com/librenms/librenms/pull/9648
- Source: https://github.com/librenms/librenms/blob/master/includes/polling/os/protelevision-t1.inc.php

## 2wcom IP-4c SCTE-35

- PEN: 21529, 2wcom GmbH.
- Notes: The IP-4c 2.17.6 release notes say firmware 2.16 added SCTE-35 splice insert support on the TS multiplexer. The notes name SNMP node `virtCslAudioEncoderScte35Spliceinsert` at `1.3.6.1.4.1.21529.1001.2.3.18.466` and say the splice payload is JSON. That OID is already indexed in `OID/#/2wcom/OIDS.csv` and was not added again. The IP-4c user manual for bundle 2.17.6 says read and write communities and SNMPv3 users are configured on the External APIs SNMP tab, and that MIB files download from the device. The manual does not print factory community defaults.
- Source: https://download.2wcom.com/download?fspath=products%2FIP-4c_BCZS%2Fsoftware%2Fip-4c+2.17.6+release+notes.pdf
- Source: https://download.2wcom.com/products/IP-4c_BCZS/manuals/en/IP-4c_User%20Manual.pdf

## Humax, Skyworth, and Entone

- Humax PEN: 16131, Humax Co., Ltd. A public Humax set-top MIB and a published sysObjectID walk were not found in this pass.
- Skyworth PEN: 38504, Skyworth. A public Skyworth MIB was not found in this pass.
- Entone PEN: 6322, Entone Technologies Ltd. A public Entone MIB was not found in this pass.
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## ServiceNow use

Classify a Cloud CV or CVA amplifier on PEN 46440 only after a live walk confirms that enterprise branch, because the MIB files were not retrieved. Classify AUDAC MAIA or RIVEA from the standard system group after confirming SNMP is enabled; do not expect a private serial OID from the checked documentation. For Harmonic XOS, use the notification REST configuration and the named trap MIB; do not invent a sysObjectID. For TRP500, use the printed community defaults only after confirming the live community, and do not apply CDM-570 serial OIDs to the amplifier.
