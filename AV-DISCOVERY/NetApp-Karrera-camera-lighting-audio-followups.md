# NetApp storage, Karrera switchers, EVS XT-VIA, and remaining camera-support, lighting, and audio notes

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are recorded only when a checked source published them. Pull request #14 head `90a9dd09` was current at the start of this pass. This branch does not change `N/NetApp/NETAPP-MIB.mib` or `OID/N/NetApp/OIDS.csv`, because pull request #14 already updates those files. PESA, NVISION, RFOptic, and the earlier intercom and optical notes were already on the remote branch in `66772dc9`.

## NetApp ONTAP

- PEN: 789. IANA lists Network Appliance Corporation.
- sysObjectID: the stored `NETAPP-MIB` assigns `netappProducts` as `{ netapp 2 }`, `netappClusteredFiler` as `{ netappProducts 3 }`, `netappNode` as `{ netappProducts 4 }`, `netappCluster` as `{ netappProducts 5 }`, and `netappVserver` as `{ netappProducts 6 }`. Datadog matches sysObjectID `1.3.6.1.4.1.789.2.*`. BMC Helix lists clustered filers such as FAS8020 at `1.3.6.1.4.1.789.2.3`, a NetApp Cluster at `1.3.6.1.4.1.789.2.5`, a NetApp Node at `1.3.6.1.4.1.789.2.4`, and a NetApp Vserver at `1.3.6.1.4.1.789.2.6`.
- sysDescr pattern: Datadog examples begin with `NetApp Release`.
- Model OID: `productModel` is `{ product 5 }`. `product` is `{ netapp1 1 }` and `netapp1` is `{ netapp 1 }`. The scalar instance is `1.3.6.1.4.1.789.1.1.5.0`.
- Serial OID: `productSerialNum` is `{ product 9 }`. The scalar instance is `1.3.6.1.4.1.789.1.1.9.0`. The MIB says the object returns unknown if the serial cannot be determined.
- Firmware OID: `productVersion` is `{ product 2 }`, instance `1.3.6.1.4.1.789.1.1.2.0`. `productFirmwareVersion` is `{ product 6 }`, instance `1.3.6.1.4.1.789.1.1.6.0`. Datadog reads the ONTAP version from sysDescr.
- Other useful OIDs: `storage` is `{ netapp1 21 }`, `enclosure` is `{ storage 1 }`, `enclTable` is `{ enclosure 2 }`, and `enclProductSerialNo` is `{ enclEntry 9 }`. The column OID is `1.3.6.1.4.1.789.1.21.1.2.1.9`.
- The repository already stores the NetApp MIB files. This branch does not change them.
- Source: `N/NetApp/NETAPP-MIB.mib`
- Source: https://github.com/DataDog/integrations-core/blob/master/snmp/datadog_checks/snmp/data/default_profiles/netapp.yaml
- Source: https://docs.helixops.ai/bin/IT-Operations-Management/Discovery/BMC-Discovery/Configipedia/What-you-can-discover/Supported-SNMP-Devices/NetApp/

## Grass Valley Karrera and Kahuna

- PEN: 4947. IANA lists Grass Valley USA, LLC. IANA 49844 is KAHUNA Ventures LLC, a different organization. Do not classify a Kahuna switcher from 49844.
- The Karrera installation manual says SNMP is optional and requires a license key tied to the frame System ID. Switcher MIBs named there are gvg-reg, gvg-element, gvg-gcp, and gvg-vsm. Those MIB files come from Grass Valley Customer Support. Public copies were not retrieved.
- The K-Frame installation manual says an unlicensed frame still runs the minimal SNMP agent from the operating system, and that licensed SNMP processes the documented variables and traps.
- A public iControl supported-device guide prints Karrera Classic frame objects under `1.3.6.1.4.1.4947.2.5.1`, including `vsmModuleStatus` `1.3.6.1.4.1.4947.2.5.1.1.1.1.6`, `vsmThFanUnitStatus` `1.3.6.1.4.1.4947.2.5.1.1.2.1.1`, and `vsmIpAddress` `1.3.6.1.4.1.4947.2.5.1.3.1.1.2`.
- The same guide prints control-panel identity objects `gcpPanelSerialNumber` `1.3.6.1.4.1.4947.2.6.1.1.4` and `gcpPanelPartNumber` `1.3.6.1.4.1.4947.2.6.1.1.5`. The guide describes the serial object as the vendor-specific serial number string for the panel, and the part-number object as the vendor-specific model name identifier.
- The checked Kahuna 9600 and 6400 installation manual text does not mention SNMP. Do not apply the Karrera license and VSM notes to Kahuna until a Kahuna source publishes the same agent.
- Source: https://www.manualsdir.com/manuals/796372/grass-valley-karrera-video-production-center-installation-v41.html?page=266
- Source: https://www.manualslib.com/manual/1991449/Belden-Grass-Valley-K-Frame.html?page=282
- Source: https://device.report/m/0af677b649dd3a66e8e77b59169533bc9df794985ecb6a64a88fdb82715d256c
- Source: https://wwwapps.grassvalley.com/docs/Manuals/switchers/kahuna_9600/13-06514-040_Kahuna_Makerik_9600_and_6400_Installation_Manual_Iss_9_Rev_3.4.pdf

## EVS XT-VIA

- PEN: 5353. IANA lists EVS Broadcast Equipment. IANA 52095 is EVS Ltd, a different organization.
- The XT-VIA technical reference lists SNMP on UDP port 161 and traps on UDP port 162. It says the default or `public` community is read-only.
- The public Zabbix template already indexed in `OID/E/EVS Broadcast Equipment/OIDS.csv` does not print a serial OID or a sysObjectID. The EVS download area still requires a customer login. No public EVS MIB file was retrieved.
- Source: https://www.hibino-provision.co.jp/support/evs/files/xtvia_TechRef_20.5_JP.pdf
- Source: https://raw.githubusercontent.com/zabbix/community-templates/main/Applications/TV_Broadcasting/template_evs_by_snmp/7.2/template_evs_by_snmp.yaml

## Elemental Live

- PEN: 37086. The existing Elemental row already records the Live communities and the version OID.
- Kentik says some Elemental Live devices answer with the generic net-snmp sysObjectID `1.3.6.1.4.1.8072.3.2.10` and a Linux sysDescr, so sysObjectID alone is not a reliable classifier. Kentik polls `serviceStatus` `1.3.6.1.4.1.37086.1.0` and `version` `1.3.6.1.4.1.37086.7.0`.
- Source: https://github.com/kentik/snmp-profiles/blob/main/profiles/kentik_snmp/elemental/elemental-device.yml
- Source: https://docs.aws.amazon.com/pdfs/elemental-live/latest/configguide/elemental-live-config.pdf

## Vendors checked with no public MIB

- Cartoni: the Lifto 25 manual says the RX Box default IP address is `192.168.1.199` and that the box works with VISCA control panels. The checked manual text does not mention SNMP. No Cartoni enterprise number was found.
- OConnor: the 120EXe operators guide describes encoded pan and tilt output on a 16-way Fischer connector. The checked guide does not describe an Ethernet or SNMP interface.
- Libec: the MPC-1 features page lists IP protocols XC, VISCA over IP, and AW, and serial protocols NU, VISCA, and AW. The checked pages do not mention SNMP. No Libec enterprise number was found.
- Manfrotto: Syrp Genie II Pan Tilt lists Bluetooth, Wi-Fi, and USB-C. The checked product pages do not mention SNMP. No Manfrotto enterprise number was found.
- Profoto: the Pro-B3 manual describes Air, Bluetooth, and the Profoto app. The About section shows serial number and firmware on the unit. Profoto support lists Air, CRMX, DMX/RDM, and Bluetooth. The checked pages do not mention SNMP. No Profoto enterprise number was found.
- Broncolor: bronAPI controls Siros, Scoro, and LED F160 units by IP address. The bronControl Wi-Fi note says UDP port 8185 must be enabled. The checked pages do not mention SNMP. No broncolor enterprise number was found.
- Nanlux: the Evoke 2400B manual lists DMX/RDM, CRMX, Art-Net, and sACN, and shows the MAC address in the network menu. The checked manual text does not mention SNMP. No Nanlux enterprise number was found.
- Dedolight: the DTneo page lists DMX512-A and RDM. DTneo+ adds CRMX and Bluetooth. The checked pages do not mention SNMP. No Dedolight enterprise number was found.
- Mole-Richardson: Vari-Junior, Vari-Senior, and Vari-Tener pages list 4-channel DMX, LumenRadio, RDM, and a Bluetooth app. The checked pages do not mention SNMP. No Mole-Richardson enterprise number was found.
- Sonance: the DSP 2-150 IP command sheet uses TCP port 52000. The PowerZone Connect Open API uses TCP port 7621 and mDNS service `_pasconnect._tcp`. The Open API uses the word OID for an output channel number. That channel number is not an SNMP object identifier. The checked documents do not mention SNMP. No Sonance enterprise number was found.
- Bluesound: the BluOS Custom Integration API uses HTTP on port 11000, except CI580 nodes that use 11000, 11010, 11020, and 11030. `/SyncStatus` returns model, model name, and a MAC value. The checked API text does not mention SNMP. No Bluesound enterprise number was found.
- McIntosh: the MX100 and MX200 manuals describe Ethernet setup and RS232 control. Network Control defaults to Off and is described as allowing RS232 commands over IP. The checked manuals do not mention SNMP. IANA hits for McIntosh are personal or unrelated organization names.
- Leon Speakers: the checked Leon download is a LEA Professional CONNECT specification. It lists Ethernet, Wi-Fi, a web interface, and third-party API control. The LEA TCP API document uses port 4321. The checked documents do not mention SNMP. No Leon Speakers enterprise number was found.
- Wisdom Audio: the DSP amplifier external control protocol uses Telnet on port 23. The checked protocol text does not mention SNMP. No Wisdom Audio enterprise number was found. IANA 8935 is Wisdom Assen BV, a different organization.
- Procella Audio: the DA-2800DSP brochure lists an Ethernet control interface and rotary address switches for preset management. The checked brochure does not mention SNMP. No Procella enterprise number was found.
- Origin Acoustics: the Origin PRO amplifier manual says configuration uses a web interface. The default wired address is `192.168.64.100`. The checked manual text does not mention SNMP. No Origin Acoustics enterprise number was found.
- SpeakerCraft: the MRA remote management guide uses UDP port 444 to enable management and TCP port 10200 for management messages. The checked guide text does not mention SNMP. No SpeakerCraft enterprise number was found.
- Niles: the Auriel design guide describes TCP/IP control of the MRC-6430. The checked guide text does not mention SNMP. IANA 26351 is NILES Werkzeugmaschinen GmbH, a different organization.
- Source: https://www.cartoni.com/wp-content/uploads/2024/03/Cartoni_Lifto25PTZ-Solution_DIUR008_Lifto25_UserManual.pdf
- Source: https://www.ocon.com/wp-content/uploads/2013/05/C1225-4980_3.pdf
- Source: https://www.libec-global.com/products/pedestal/features_MPC-1.html
- Source: https://www.manfrotto.com/global-en/genie-ii-pan-tilt-sy0031-0001/
- Source: https://www.manualslib.com/manual/3635857/Profoto-Pro-B3.html
- Source: https://broncolor.swiss/products/bronapi-python-interface
- Source: https://broncolor.swiss/assets/img/Support/Downloads/bronControl-MAC-PC/Instructions_WiFi_connection_bronControl_V2.0_beta.pdf
- Source: https://cdn-aliyun.nanlux.com/release/1768006773477-091406-11338834471-Evoke+2400B%E8%8B%B1%E6%96%87%E8%AF%B4%E6%98%8E%E4%B9%A6%EF%BC%88NANLUX%EF%BC%89D%E7%89%88P00010-SM-002_D02+W.pdf
- Source: https://dedo.lighting/dtneo/
- Source: https://www.mole.com/vari-junior-led
- Source: https://www.ambertech.com.au/Documents/BRAND%20Documents%202018%20onwards/Sonance/Sonance%20IP%20Commands%20March%202016%20V1.3.xlsx
- Source: https://images.salsify.com/images/vvbm6qkvqkj23mr6x4nq/Open%20API%20for%20Installers_Sonance_2026.24.1.pdf
- Source: https://bluesoundprofessional.com/wp-content/uploads/2025/06/BluOS-Custom-Integration-API_v1.7.pdf
- Source: https://www.mcintoshlabs.com/-/media/Files/mcintoshlabs/DocumentMaster/us/MX100-OM-24109802.pdf
- Source: https://www.leonspeakers.com/amfile/file/download/file/364/product/3021/
- Source: https://leaprofessional.com/wp-content/uploads/2020/10/LEA-Open-API-TCP-Protocol-October-2020.pdf
- Source: https://www.wisdomaudio.com/wp-content/uploads/2026/10/Wisdom_DSP-Amplifier_ExternalControlProtocol_Release-v2.pdf
- Source: http://files.d-tools.com/Visualizations/Approved/Procella%20Audio/Documents/Procella%20Audio_DA-2800DSP_Brochure1.pdf
- Source: https://originpro.com/wp-content/uploads/2024/06/OriginPRO-1RU-Amps-Manual_w-8channel_05-01-24.pdf
- Source: https://manualzz.com/doc/22711338/speakercraft-mra-series-audio-system-user-manual
- Source: https://nilesaudio.com/sites/nilesaudio.com/files/_/techsupport/pdf/niles_auriel_designguide_rev-b0_0718_web.pdf

## ServiceNow use

Classify a NetApp filer from sysObjectID under `1.3.6.1.4.1.789.2` and read `productSerialNum.0`. Classify a Karrera control panel from `gcpPanelSerialNumber` only after a walk shows the Grass Valley 4947 tree, and only when the SNMP license is installed. Do not classify Kahuna from the KAHUNA Ventures enterprise number, and do not classify Kahuna from the Karrera VSM objects until a Kahuna source publishes them. Classify EVS only after a walk shows the 5353 tree. Do not classify Elemental Live from the net-snmp sysObjectID alone. Do not classify Cartoni, OConnor, Libec, Manfrotto, Profoto, broncolor, Nanlux, Dedolight, Mole-Richardson, Sonance, Bluesound, McIntosh, Leon Speakers, Wisdom Audio, Procella, Origin Acoustics, SpeakerCraft, or Niles from an SNMP System OID row in this catalog.
