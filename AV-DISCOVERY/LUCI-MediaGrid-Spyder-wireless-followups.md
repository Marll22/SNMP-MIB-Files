# LUCI Studio, MediaGrid, Spyder, and remaining wireless and lighting follow-ups

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are recorded only when a checked source published them. Pull request #14 head `01556e07` was current during this pass. This branch does not change Harmonic MIB files already stored under `H/Harmonic`, and it does not change PR #14 files.

## Technica Del Arte LUCI Studio

- PEN: 48041. IANA lists Technica Del Arte BV.
- Notes: the LUCI knowledge base says SNMP remote control is provided by LUCI Studio Manager and requires the Ember+ plugin. GET and SET requests use port 161 unless that port is already taken. Traps use port 162.
- Status OID: the page prints status as `1.3.6.1.4.1.48041.32.x.2`, where `x` is the LUCI Studio instance number. The example for instance 3 is `1.3.6.1.4.1.48041.32.3.2`.
- Other useful OIDs: caller ID `1.3.6.1.4.1.48041.32.x.3`, jitter `.x.4`, instance name `.x.5`, and command `.x.6`. Trap id is `1.3.6.1.4.1.48041.32.x.1`.
- The same page lists `1.3.6.1.2.1.1.1` as System name and says the current value is `LUCI Studio PC`. Standard MIB-II names `1.3.6.1.2.1.1.1` as sysDescr. Confirm a live walk before using that string as sysDescr.
- No serial OID or public MIB file was published. No default community string was printed.
- Source: https://technicadelarte.com/kb/?page_id=6835
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## Harmonic MediaGrid

- PEN: 11141. IANA lists Omneon Video Networks. Harmonic SystemManager 6.2 says 11141 is the enterprise number for Harmonic products. IANA lists 1563 as Harmonic Lightwaves and 4466 as Harmonic Video Network.
- Notes: SystemManager 6.2 says MediaGrid ContentServers and ContentDirectors run NET-SNMP agents. The read-only community is `omneon`. Queries for ContentDirector data go to ContentDirectors, and queries for ContentServer data go to ContentServers. The guide names `omneon.mib`, `omneon-trap.mib`, `omneon-mds.mib`, and `omneon-ss.mib` under `D:\Omneon\manager\mibs`. Public copies of those files were not retrieved. GitHub code search returned no file. The Omneon FTP path used by the MediaDeck guide did not return a listing. No numeric MediaGrid serial OID was printed.
- Source: https://manualzz.com/doc/28146523/harmonic-systemmanager-6.2-user-guide
- Source: AV-DISCOVERY/Omneon.md

## Christie Spyder

- PEN: 25766. IANA lists Christie Digital Systems.
- Notes: the Spyder-S API guide says control uses UDP port 11116. The `RFI` command returns frame model, IP address, and software version. The `RHI` command returns MAC address and model name. The checked Spyder guides do not mention SNMP and do not print a MIB or sysObjectID. Christie projector SNMP identification remains in the existing Christie rows. Velvet LED MIB files stay with PR #14.
- Source: https://www.christiedigital.com/globalassets/resources/public/spyder-s-api-commands-version-6.1.3.pdf
- Source: https://qed-productions.com/downloads/christie/Christie-Spyder-X80-Serial-Command.pdf

## Sony DWX wireless

- PEN: 122 is already used for Sony projectors and camera control units.
- Notes: the DWR-R03D operating instructions describe Ethernet, Dante, Wireless Studio, and Cross Remote. The extracted manual text does not mention SNMP. Wireless Studio is the documented network control path. Do not classify a DWX receiver from the projector or HDCU SNMP notes.
- Source: https://www.sony.com/electronics/support/res/manuals/4739/7d6b3bd533baa4a3b986b50bdb9d991b/47398260M.pdf
- Source: https://pro.sony/ue_US/products/dwx-series-software/wireless-studio

## Amphenol Procom CSR-DMT and Site Control Unit

- Notes: the CSR-DMT manual prints PIN 2 OIDs `1.3.6.1.4.1.48690.6.2.1.11.2` and `1.3.6.1.4.1.48690.6.2.1.6.2`, and says the MIB downloads from the module web page. IANA lists 48690 as Teltonika. Those printed OIDs are not recorded as a Procom classifier. The Amphenol Site Control Unit guide says the unit can be given an SNMP server IP address and does not print OIDs or a MIB filename. No Procom enterprise number was found. IANA 2820 is Procom Technology, a different organization.
- Source: https://www.manualslib.com/manual/4201526/Amphenol-Procom-Csr-Dmt.html?page=18
- Source: https://amphenol-antennas.com/wp-content/uploads/2016/09/Amphenol_User_Manual_SCU-xxx-01.pdf

## Vendors checked with no public MIB

- Adeas: the ST 2110 pages describe FPGA IP cores, NMOS, and a web GUI. The checked pages do not mention SNMP. No Adeas enterprise number was found.
- Macnica: the ST 2110 and MEP100 pages describe NMOS and the M2S API. The checked pages do not mention SNMP. IANA lists 45518 as Macnica Inc. and 47766 as MACNICA FUJI ELECTRONICS HOLDINGS, INC. No Macnica ST 2110 MIB was found.
- Krix: KA-1000X4 and KA-2700X4 pages list Ethernet control. The checked pages do not mention SNMP. IANA 21088 is krix.biz Internetdienstleistungen, not Krix Loudspeakers.
- PR Lighting: the support page lists manuals and fixture libraries. The checked page does not list a MIB. No PR Lighting enterprise number was found.
- LD Systems / Adam Hall: QUESTRA lists OSC, TCP, UDP, HTTP, and mDNS. The XECI card guide lists a default IP of `192.168.0.192` and QUESTRA discovery. The checked pages do not mention SNMP. No Adam Hall enterprise number was found.
- Point Source Audio: the support page lists microphone manuals. The checked pages do not mention SNMP.
- Royer Labs: product pages describe analog ribbon microphones with XLR outputs. The R-121 manual does not describe a network interface.
- Binary / Snap One: the B-660 matrix pages list Telnet, web UI, RS-232, and IR. The checked pages do not mention SNMP. WattBox notes are already cataloged separately.
- Source: https://adeas.nl/amd-st2110/
- Source: https://www.macnica.com/eu/atd-europe/en/solutions/broadcast-proav-solutions/
- Source: https://www.krix.com.au/product/ka-1000x4
- Source: http://www.pr-lighting.com/support/index.html
- Source: https://www.ld-systems.com/en/software/questra
- Source: https://www.point-sourceaudio.com/support/
- Source: https://www.royerlabs.com/microphones
- Source: https://www.snapav.com/shop/en/snapav/binary-660-series-4k-hdr-hdmi-matrix-switcher-4x4-b-660-mtrx-4x4-a

## ServiceNow use

Classify LUCI Studio only after a walk returns `1.3.6.1.4.1.48041.32` objects, then read the instance status and name OIDs. Classify MediaGrid with community `omneon` only after a walk returns enterprise 11141 objects. Do not classify Spyder, DWX, Adeas, Macnica, Krix, PR Lighting, LD Systems, Point Source Audio, Royer, or Binary from an SNMP System OID row in this catalog. Do not classify a CSR-DMT from enterprise 48690.
