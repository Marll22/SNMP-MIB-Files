# Extron IN1808 IPCP SNMP, Christie 4K40-RGB SNM+READ defaults, tvONE CORIOmaster ports, Shure MXA910 ports, and Black Box SM260A OIDs

SNMP identification notes for ServiceNow Discovery. Pull request #14 head `2cf53b37` was current before this commit. This commit does not change Christie MIB files, Christie OID files, Extron MIB files, QSC MIB files, or `OID/README.md`.

## Extron IN1806 and IN1808 base scalers

- PEN: 18026.
- User guide 68-3131-01 Rev. B describes IN1806 and the IN1808 base model. The fetched guide text does not mention SNMP.
- Source: https://media.extron.com/public/download/files/userman/68-3131-01_B_IN1806-1808_UG.pdf

## Extron IN1808 IPCP models

- PEN: 18026.
- The same IN1808 guide says IN1808 IPCP SA and IN1808 IPCP MA 70 include a built-in IPCP Pro 355M control processor, and IN1808 IPCP Q SA and IN1808 IPCP Q MA 70 include a built-in IPCP Pro 355M Q xi control processor. The guide points to the IPCP Pro Series User Guide for that processor.
- IPCP Pro Series User Guide 68-2438-01 Rev. M says Toolbelt SNMP controls enable or disable SNMP and set contact, location, and community name. Supported security levels are MIB-II and SNMPv2c. The fetched guide text does not print a factory community named `public`.
- Pro Series control systems network ports guide 68-2961-01 lists UDP 161 as the SNMP service on IP Link Pro control processors.
- Source: https://media.extron.com/public/download/files/userman/68-2438-01_M_IPCP_Pro_UG.pdf
- Source: https://media.extron.com/public/download/files/userman/68-2961-01_K_ControlSystNetworkPorts.pdf

## Christie D4K40-RGB and Roadie 4K40-RGB

- PEN: 25766.
- Technical reference 020-102972-07 applies to D4K40-RGB and Roadie 4K40-RGB. Command `SNM+READ` sets the password for SNMP notifications. Default password is `private`. Maximum 32 characters. The example sets the SNMP read community name to `public`.
- Christie serial protocol over Ethernet uses port 3002.
- Source: https://www.christiedigital.com/globalassets/resources/public/020-102972-07-Christie-LIT-TECH-4K40-RGB-API.pdf

## Christie Mirage 4K40-RGB

- PEN: 25766.
- Technical reference 020-103028-06 says `SNM+READ` default password is `private`. The example sets the SNMP read community name to `public`.
- Source: https://www.christiedigital.com/globalassets/resources/public/020-103028-06-Christie-LIT-TECH-Mirage-4K40-RGB-API.pdf

## tvONE CORIOmaster required ports

- PEN: 63283.
- tvONE support article Required Network Ports lists TCP 80 HTTP REST, TCP 10001 C3 API, UDP 10001 CORIOdiscover, UDP 69 TFTP, and TCP 443 HTTPS/REST. The fetched article does not list UDP 161 or SNMP.
- Source: https://support.tvone.com/hc/en-us/articles/18769794696210-Required-Network-Ports

## Shure MXA910

- PEN: 49563.
- MXA910 user guide version 14 lists Shure Control SNMP TCP 161 and TCP 162 as Not supported and Closed. Dante Audio lists UDP 162 SNMP as Used by Dante. That Dante port is not a Shure SNMP agent.
- Source: https://www.unifiedcommunications.com/documents/pdf/Shure-MXA910-ug.pdf

## Black Box SM260A and SM262A A/B switching system

- Black Box Corp. IANA PEN is 6878. The SM260A and SM262A user manual prints the A/B switch MIB under `1.3.6.1.4.1.9477`. IANA enterprise number 9477 is Market Central, Inc., not Black Box Corp.
- The manual says traps carry sysObjectID `1.3.6.1.4.1.9477.1`.
- Printed objects include `abSystemGangPort` `1.3.6.1.4.1.9477.1.4.1`, rack software version `1.3.6.1.4.1.9477.1.4.2.1.5`, rack name `1.3.6.1.4.1.9477.1.4.2.1.6`, switch port `1.3.6.1.4.1.9477.1.4.3.1.2`, and switch name `1.3.6.1.4.1.9477.1.4.3.1.4`.
- The network setup example sets read community `public` and write community `private`. The example `GET ALL` output also shows those community names. The fetched manual does not label those values as factory defaults.
- No public MIB file was retrieved. These OIDs are indexed as web-documented values.
- Source: https://bbpimassetsp-aza7efghcfa8c2dh.a03.azurefd.net/resources/sm262a_user_rev1_22939.pdf

## Black Box SM960A Pro Switching System Plus

- The SM960A SNMP Controller Card setup example sets `readcommunityname public` and `writecommunityname private`. The fetched product sheet prints MIB path `[abSwitchSystem] – 1.3.6.1.4.1.9477.1.4`.
- Source: https://cdn.cs.1worldsync.com/e1/df/e1df61dd-6bbb-4326-aa07-cbf3e710abb5.pdf

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
