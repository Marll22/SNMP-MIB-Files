# Access Networks, Yodeck, Screenly, and remaining venue follow-ups

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are recorded only when a checked source published them. Pull request #14 head `bcfbd648` already updates Foundry MIB and OID files; this branch does not change those files.

## Access Networks ANX 7150

- PEN: no Access Networks enterprise number was found. IANA lists 24022 as Optelian Access Networks Corp., 26315 as Asian Access Networks Pte Ltd., and 35760 as Optical Access Networks Lab. Those registrations are different organizations.
- sysObjectID: Access Networks announced the ANX 7150 line as its own branded stackable switches replacing the Ruckus ICX switch series. The ANX 7150 data sheet lists SNMPv1/v2c, SNMPv3, sFlow, and an embedded web manager. The RUCKUS FastIron 10.0.10 MIB reference publishes these ICX 7150 sysObjectID values under Foundry enterprise 1991:
  - stack switch `1.3.6.1.4.1.1991.1.3.48.10.1`
  - stack router `1.3.6.1.4.1.1991.1.3.48.10.2`
  - 24-port switch `1.3.6.1.4.1.1991.1.3.64.1.1.1.1`
  - 24-port PoE switch `1.3.6.1.4.1.1991.1.3.64.1.2.1.1`
  - 48-port switch `1.3.6.1.4.1.1991.1.3.64.2.1.1.1`
  - 48-port PoE switch `1.3.6.1.4.1.1991.1.3.64.2.2.1.1`
  - 48-port PoE full-power switch `1.3.6.1.4.1.1991.1.3.64.2.3.1.1`
  - 48ZP switch `1.3.6.1.4.1.1991.1.3.64.2.4.1.1`
  - C12 PoE switch `1.3.6.1.4.1.1991.1.3.64.3.1.1.1`
- sysDescr pattern: no Access Networks sysDescr string was published in the sources checked. A public Netdisco walk of a Ruckus ICX7150-C12-POE returned sysDescr starting with `Ruckus Wireless, Inc. ICX7150-C12-POE`. Confirm the live sysDescr before treating an ANX switch as Access Networks branded.
- Serial OID: the stored `FOUNDRY-SN-AGENT-MIB` defines factory serial `snChasFactorySerialNumber` `1.3.6.1.4.1.1991.1.1.1.1.29`. Chassis serial `snChasSerNum` is `1.3.6.1.4.1.1991.1.1.1.1.2`. The FastIron MIB reference says `snChasSerNum` is the EEPROM value derived from the lowest three octets of the lowest MAC address, and that it is not the serial number on the device label. Per-stack unit serial column `snChasUnitSerNum` is `1.3.6.1.4.1.1991.1.1.1.4.1.1.2`.
- Firmware OID: `snAgImgVer` `1.3.6.1.4.1.1991.1.1.2.1.11`.
- SNMP versions: the ANX 7150 data sheet lists SNMPv1/v2c and SNMPv3.
- Notes: Foundry MIB and OID files were left unchanged because PR #14 already updates them. The stored Foundry OID index does not list the ICX 7150 registration objects. Classify an ANX 7150 from the ICX 7150 sysObjectID only after a walk returns enterprise 1991. Do not use Ruckus wireless PEN 25053 for these switches.
- Source: https://ravepubs.com/access-networks-stackable-switches-replacing-ruckus-icx-switch-series/
- Source: https://www.accessnetworks.com/wp-content/uploads/2022/02/AN_ANX7150-Data-Sheet_0325.pdf
- Source: https://docs.ruckusnetworks.com/prod/ruckus-docs/fastiron-10010-mibref/$/RegistrationMIBDefinitionGUID-94B36C63-8702-4882-BD03-37021DE894AF16en-US
- Source: https://docs.ruckusnetworks.com/prod/ruckus-docs/fastiron-10010-mibref/$/GeneralchassisinformationGUID-A7714FC2-A19F-4EFF-8CB7-881B9DDD25C14en-US

## Yodeck

- PEN: no Yodeck enterprise number was found.
- Notes: The Yodeck player page describes a cloud-managed Raspberry Pi player and does not mention SNMP. A community project named Yodmon polls the Yodeck API and exposes player status through a net-snmp `pass_persist` agent under `1.3.6.1.4.1.99999.1.1`. That enterprise number is not a Yodeck IANA assignment. Do not classify a Yodeck player from `99999`.
- Source: https://www.yodeck.com/yodeck-player/
- Source: https://git.stranto.com/cgasser/Yodmon/src/commit/3889bc971a7bc96742403adad359f97fba43791c/zabbix_template.yaml

## Screenly

- PEN: no Screenly enterprise number was found.
- Notes: Screenly network requirements say screens connect outbound only on ports 443, 123, and 53. ScreenlyOS devices have no open ports by default. An optional Node Exporter can be enabled on port 9100 for Prometheus metrics. The checked pages do not describe an SNMP agent.
- Source: https://www.screenly.io/docs/it-requirements/overview/what-the-network-needs/
- Source: https://www.screenly.io/docs/screens/settings/advanced/

## Projecta, Screen Research, Trompeter, and YesTech

- Projecta: the Easy Install accessory list includes relay box `10800068`, RS232/RS422 kit `10800080`, and RS232/RS422 with IP control kit `10800085`. The checked accessory pages do not mention SNMP.
- Screen Research: MCS interfaces list 12V trigger, IR, RF, RS232, and TCP/IP. The ATC-1200 TCP/IP interface manual prints factory address `192.168.2.125` and uses TCP port 5000 with the MCS-N IP system. The checked pages do not mention SNMP.
- Trompeter: Cinch catalogs describe passive coax, twinax, and triax patch panels. No Trompeter SNMP agent or MIB was found.
- YesTech: the support download page lists brochures and does not publish a YesTech MIB. LED walls from this class of vendor are often driven by a sending-card vendor. NovaStar COEX and H Series SNMP facts remain under the NovaStar identification rows. Do not classify a YesTech panel from NovaStar OIDs unless a walk shows that tree.

## 1 SOUND, Wirecast, Color Kinetics, and remaining AV products

- 1 SOUND: Panorama Active pages list AES67, and the Panorama 65 announcement also lists Milan/AVB and Dante. The resource library points amplifier presets to Powersoft ArmoníaPlus. The checked pages do not mention SNMP. Do not classify a 1 SOUND loudspeaker from Powersoft OIDs unless a walk shows the amplifier.
- Wirecast: the Wirecast 16.2 Windows user guide describes audio monitoring and streaming. The extracted guide text does not mention SNMP.
- Telestream Lightspeed Live: the Live Capture guide says MIB files are on the server under `C:\Program Files\Telestream\Live Stream Server` and on the product media in the SNMP folder. The Live Stream data sheet lists SNMP monitoring. No public Lightspeed MIB or numeric OID was retrieved. PEN 47445 remains Telestream LLC.
- Telestream DIVA: the DIVA administration guide says the SNMP agent uses the Windows SNMP service. A Telestream support article says to load `mib_A_1.my` from the DIVA SNMP agent folder and names community `public`. No public DIVA MIB file was retrieved.
- Telestream Sentry: the Sentry Series user manual says Sentry supports up to four SNMP trap destinations and can send alert traps. The manual does not print numeric OIDs or a MIB filename.
- Color Kinetics: the KiNET whitepaper describes UDP light data on port 6038 and discovery ports 6039, 6041, and 6045. The checked Color Kinetics pages do not mention SNMP. Signify PEN 56314 is used by the Trulifi LiFi controller MIB guide and is not a Color Kinetics luminaire classifier.
- Radio Active Designs: the UV-1G manual describes USB PC programming and a Base Link RJ-45 jack between base stations. The extracted manual text does not mention SNMP.
- HuddleCamHD: the SimplTrack2 manual lists TCP/IP, UDP, HTTP, RTSP, RTMPS, DHCP, and multicast, plus VISCA over RS-232. The support page lists VISCA over IP and HTTP-CGI commands. The checked pages do not mention SNMP.
- ArKaos: the MediaMaster 6 guide lists Art-Net, DMX USB, MSEX, MIDI, and Remote Player Telnet control. The checked guide text does not mention SNMP.
- Unity Intercom: the Unity Intercom 3 server manual describes UDP and TCP on default port 20101 and Bonjour discovery. The extracted manual text does not mention SNMP. Cisco Unity Connection `CISCO-UNITY-MIB` is a different product.
- Source: https://www.telestream.net/pdfs/user-guides/Wirecast-16-User-Guide-Windows.pdf
- Source: https://www.telestream.net/pdfs/user-guides/Sentry-Series-Video-Quality-Monitors-User-Manual-V10.6-077320205.pdf

## ServiceNow use

Add an SNMP System OID row for an Access Networks ANX 7150 only after a walk returns an ICX 7150 sysObjectID under `1.3.6.1.4.1.1991`. Prefer `snChasFactorySerialNumber` for the printed serial, and treat `snChasSerNum` as the EEPROM value described by Ruckus. Do not add SNMP System OID rows for Yodeck, Screenly, Projecta, Screen Research, Trompeter, YesTech, 1 SOUND, Wirecast, Color Kinetics, Radio Active Designs, HuddleCamHD, ArKaos, or Unity Intercom from this catalog. For Lightspeed Live and DIVA, classify only after a walk of the installed agent returns a sysObjectID.
