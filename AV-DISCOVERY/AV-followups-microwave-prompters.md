# Microwave links, playout software, robotics, and prompters

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source or from a MIB already stored in this repository. Empty cells mean the source did not publish that value.

## SAF Tehnika

- PEN: 7571
- Model OID: Integra-B `integraBsysDeviceProductModel` `1.3.6.1.4.1.7571.100.1.1.7.1.4.13`. IP radio model `product` `1.3.6.1.4.1.7571.100.1.1.5.1.1.1.1`.
- Serial OID: Integra-B `integraBsysDeviceSerial` `1.3.6.1.4.1.7571.100.1.1.7.1.4.12`. Integra-E serial is `1.3.6.1.4.1.7571.100.1.1.7.9.4.12`. Integra-X serial is `1.3.6.1.4.1.7571.100.1.1.7.10.4.12`. FreeMile 60 serial is `deviceSerialNo` `1.3.6.1.4.1.7571.100.1.1.12.3.2`.
- Other useful OIDs: IP radio transmit frequency `radioTxFrequency` `1.3.6.1.4.1.7571.100.1.1.5.1.1.1.10.1.9`; receive level `radioRxLevel` `1.3.6.1.4.1.7571.100.1.1.5.1.1.1.10.1.5`.
- Notes: LibreNMS copies of `SAF-ENTERPRISE` last updated `201708120000Z`, `SAF-INTEGRAB-MIB` last updated `201904230000Z`, and `SAF-IPRADIO` version 1.1.9 dated 2014-01-16 were newer than the repository copies. The three newer modules passed `smilint -l 3` aside from the existing missing-revision warning on `SAF-ENTERPRISE`, compiled with mibdump, and resolved with `snmptranslate`. The repository copies were replaced. `SAF-FREEMILE60-MIB` differed from the LibreNMS copy only by a trailing newline and was left unchanged.
- Source: https://github.com/librenms/librenms/tree/master/mibs/saf
- Source: https://mibs.librenms.org/mib/saf/SAF-IPRADIO/

## Exalt Communications

- PEN: 25651
- Model OID: `modelName` `1.3.6.1.4.1.25651.1.2.1.1`
- Serial OID: `serialNumber` `1.3.6.1.4.1.25651.1.2.1.3`
- Firmware OID: LibreNMS lists `firmwareVersion` at `1.3.6.1.4.1.25651.1.2.1.5`
- Notes: The eight Exalt modules are already stored under `E/Exalt`. LibreNMS copies of seven modules matched the repository files. `QOS.mib` differs only in unused import names. The repository copy was retained.
- Source: https://mibs.librenms.org/mib/exalt/ExaltComProducts/

## SIAE Microelettronica, Ceragon, Aviat, and Cambium

These microwave vendors already have MIB files in this repository. This pass confirmed the stored modules and did not add duplicates.

- SIAE PEN 3373. Modules are stored under `S/SIAE Microelettronica`. LibreNMS lists `SIAE-RADIO-SYSTEM-MIB` at `1.3.6.1.4.1.3373.1103.80`.
- Ceragon PEN 2281. `CERAGON-MIB` is stored under `C/Ceragon`.
- Aviat PEN 2509. Modules are stored under `A/Aviat WTM`, including `AVIAT-RF-MIB` and `AVIAT-SWMANAGEMENT-MIB`.
- Cambium PEN 17713. PTP modules including `CAMBIUM-PTP670-MIB` are stored under `C/Cambium`.

## Dalet

- Notes: Dalet Dashboard documentation describes Icinga-based monitoring of Dalet services. The pages checked do not publish a Dalet device MIB. No Dalet organization name was found in the IANA enterprise file checked. PEN 32473 is the documentation example number, not a Dalet assignment.
- Source: https://dalet.com/blog/power-monitoring/
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## Vinten

- Notes: VRC and ICE documentation describes Ethernet control of robotic heads. The Ross Caprica sheet configures Vinten as a TCP robotic camera device. SNMP is not listed in those documents. No Vinten organization name was found in the IANA enterprise file checked.
- Source: https://www.vinten.com/wp-content/uploads/2023/08/4_vrc-systems.pdf
- Source: https://documentation.rossvideo.com/files/Manuals/Automation%20&%20Control/Caprica/Device%20Setup%20Sheets/Robotic%20Cam/Vinten.pdf

## Autoscript and Autocue

- Notes: The WP-IP manual documents a licensed REST automation interface. SNMP is not listed. No Autoscript or Autocue organization name was found in the IANA enterprise file checked. IANA lists Vitec Group Communications Limited as PEN 23156 and VITEC as PEN 53174. Those registrations were not confirmed as the prompter products.
- Source: https://autoscript.tv/wp-content/uploads/2026/10/WP-IP-Installation-Operation-Manual-V1-15-1-107.pdf

## CueScript

- Notes: The CueB setup guide documents CueTALK over Ethernet and lists TCP and UDP ports used by CueiT, including TCP 4004. SNMP is not listed for CueB. An openGear partner-frame listing says the frame networking controller supports SNMP; that is the openGear frame agent, not a CueScript prompter MIB.
- Source: http://www.cuescript.tv/downloads/Manuals/CueB_Setup_Guide.pdf


## Afar Communications

- PEN: 23195
- Serial OID: `afarSerialNo` `1.3.6.1.4.1.23195.1.1.1`
- Other useful OIDs: `afarTemperature` `1.3.6.1.4.1.23195.1.1.3`; `afarLinkMyRssi` column `1.3.6.1.4.1.23195.1.2.1.8`
- Notes: See `AV-DISCOVERY/Afar-Communications.md`. The committed MIB is `A/Afar Communications/AFAR-PMP.mib`.
- Source: https://afar.net/download/afar-pmp.mib

## Infinet Octopus

- PEN: 3942
- Other useful OIDs: `octRadio` `1.3.6.1.4.1.3942.5.1`; `octTemperature` `1.3.6.1.4.1.3942.5.1.1.5`
- Notes: See `AV-DISCOVERY/Infinet.md`. Stored WANFleX modules were left unchanged because PR #14 already changes those paths. The two Octopus modules were added.
- Source: https://ftp.infinet.ru/pub/Firmware/MIBS/

## ServiceNow use

For SAF Integra-B, classify with a walked sysObjectID when one is observed, and use `integraBsysDeviceSerial` and `integraBsysDeviceProductModel` after confirming those instances. For Exalt, use `modelName` and `serialNumber` from `ExaltComProducts`. Do not invent sysObjectIDs for Dalet, Vinten, Autoscript, or CueScript.
