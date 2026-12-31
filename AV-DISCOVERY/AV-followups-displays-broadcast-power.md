# Display, broadcast, lighting, and power follow-ups

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources. Empty fields mean the checked source did not publish that value.

## Harmonic Spectrum and Scopus

- PEN: 11141 Omneon Video Networks for Spectrum SystemManager. 1563 Harmonic Lightwaves for NSG9000. 4466 Harmonic Video Network, formerly Tadiran Scopus.
- Notes: Spectrum SNMP facts are in Omneon.md. The repository already indexes Scopus IRD-2900 sensor OIDs under 1.3.6.1.4.1.4466 from a Zabbix template. `SCOPUS-COMMON-NOTIFICATIONS-MIB` is named by Oracle Unified Assurance. Public copies of that MIB were not retrieved. GitHub code search returned no file. mibsdepot and circitor blocked automated download.
- Source: https://docs.oracle.com/en/industries/communications/unified-assurance/7.0/device-support/device-support-overview.html

## Mitsubishi FL7000U

- PEN: 409, IANA name Mitsubishi Electric Corporation. A projector walk was not published in the sources checked.
- Notes: The FL7000U user manual documents LAN control through ProjectorView, Telnet, and PJLink Class 1. The fetched manual text does not mention SNMP. No public Mitsubishi projector MIB was found.
- Source: https://cdn.agilitycms.com/mesca/projectors/manual_fl7000.pdf
- Source: https://www.manualslib.com/manual/104627/Mitsubishi-Fl7000u.html?page=2

## Acer projectors

- PEN: 1050, IANA name Acer Incorporated. Acer ASM server MIBs under 1.3.6.1.4.1.1050.25 are a different product line.
- Notes: The Acer projector LAN Application Guide lists Crestron port 41794, Extron port 2023, PJLink port 4352, AMX Device Discovery port 9131, Telnet port 23, and HTTP port 80. SNMP is not listed. No public Acer projector MIB was found.
- Source: https://global-download.acer.com/GDFiles/Document/User%20Manual/User%20Manual_Acer_1.0_A_A.pdf?BC=ACER&LC=en&OS=ALL&SC=EMEA_27&Step3=PL6520&acerid=638673641921042379

## HP projectors

- PEN: 11, IANA name Hewlett-Packard. LibreNMS HP MIB list covers printers, switches, and servers, not projectors.
- Notes: The HP vp6310 series guide documents RS-232 room-controller commands, including VERS for model and firmware and SNUM for serial number. The fetched guide text does not mention SNMP. No public HP projector MIB was found.
- Source: https://www.manualslib.com/manual/277236/Hp-Vp6310.html
- Source: https://mibs.librenms.org/vendors/hp/

## Dukane projectors

- Notes: Dukane 8232, 8929W, and 8111H manuals document SNMP. Standard MIB-2 objects named are sysName, sysLocation, and sysContact. The enhanced projector MIB is downloaded from the projector Web Control Port Settings page. No public Dukane MIB file was found. Several Dukane network manuals match the Hitachi/Maxell projector SNMP procedure.
- Source: https://www.manualslib.com/manual/2685232/Dukane-8232.html?page=93
- Source: https://manualsdump.com/en/manuals/dukane-8937model-8931w-8930model-8929w-8755n/127893/58

## Leyard

- Notes: FacilityOS lists Leyard LED signage as SNMP v3 and MQTT, with the point map marked unconfirmed. No Leyard PEN or public MIB was found. Planar displays remain under Planar PEN 19125. NovaStar COEX SNMP uses PEN 319 and is already indexed under NovaStar; that tree is not a Leyard MIB.
- Source: https://www.facilitysystem.com/en/brands/leyard/

## Huddly

- Notes: Huddly IQ documentation describes a Node and .NET SDK, not SNMP. No Huddly PEN was found.
- Source: https://www.huddly.com/sdk/
- Source: https://developer.huddly.com/

## ChamSys MagicQ and High End Systems Hog 4

- Notes: MagicQ networking docs list Art-Net, sACN, a web server, and the ChamSys remote Ethernet protocol. Hog 4 manuals document HogNet, Art-Net, sACN, and OSC. SNMP is not listed in the sources checked.
- Source: https://uk.chamsyslighting.com/software/networking/
- Source: https://www.etcconnect.com/webdocs/controls/hog/html/en/index.htm

## Martin Audio, Mackie, PreSonus, and RCF

- Notes: Martin Audio Vu-Net uses the U-Net protocol. No Martin Audio, Mackie, PreSonus, or RCF PEN was found in the IANA file checked. No public SNMP MIB was found for those brands in this pass.
- Source: https://martin-audio.com/downloads/userguides/Vu-Net%202%20User%20Guide%204.8.pdf

## Grass Valley K2 and Karrera

- PEN: 4947
- Notes: Karrera installation manual page 266 names gvg-reg, gvg-element, gvg-gcp, and gvg-vsm and says the switcher MIBs come from Grass Valley Customer Support. K2 manuals name gvg-reg, gvg-element, gvg-prod, gvg-drs, gvg-tcm, and gvg-manclient. The live Grass Valley documentation host returned HTTP 403. GitHub code search for GVG-ELEMENT-MIB and gvg-reg.mi2 returned no file. oidview lists one Grass Valley Group MIB; the live oidview site returned 403.
- Source: https://www.manualsdir.com/manuals/796372/grass-valley-karrera-video-production-center-installation-v41.html?page=266
