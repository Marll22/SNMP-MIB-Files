# Christie H Series and GS 555/630 private communities, TruLife+, Roadie, D4K, and Mirage SNM+READ defaults, Jazz Series community field, Sony PHZ61 SNMP, Barco G60, Poly snmp.enable, and BrightSign community parameters

SNMP identification notes for ServiceNow Discovery. Pull request #14 head `2cf53b37` was current before this commit. That branch changes Christie MIB files. This commit does not change Christie MIB files, Christie OID files, Barco OID files, Sony MIB files, Polycom MIB files, or `OID/README.md`.

## Christie H Series D12HD-H and D12WU-H

- PEN: 25766.
- User manual 020-000772-02 says SNMP Read Community default setting is `private`. The manual calls that value a plain-text password that must also be entered in the MIB browser. Network factory reset restores SNMP Read Communication to `private`, trap IP and SMTP IP to `0.0.0.0`, and LAN IP to `192.168.0.100`.
- Do not use the LW555 or DHD800 `public` default for these H Series models.
- Source: https://www.christiedigital.com/globalassets/resources/public/020-000772-02-christie-lit-man-usr-h-series.pdf

## Christie GS Series DHD630-GS, DWU630-GS, DHD635-GS, and DWU635-GS

- PEN: 25766.
- User manual 020-001213-02 says SNMP Read Community default setting is `private`. The network settings screen prints SNMP Read Community `private`. Network factory reset restores SNMP Read Community to `private`, trap IP and SMTP IP to `0.0.0.0`, and LAN IP to `192.168.0.100`.
- Source: https://www.christiedigital.com/globalassets/resources/public/020-001213-02-christie-lit-man-usr-gs-630-635.pdf

## Christie GS Series DWX555-GS, DHD555-GS, and DWU555-GS

- PEN: 25766.
- User manual 020-000724-03 says SNMP Read Community default setting is `private`.
- Source: https://www.christiedigital.com/globalassets/resources/public/020-000724-03-christie-lit-man-usr-gs-series.pdf

## Christie TruLife+ serial API

- PEN: 25766.
- Technical reference 020-103316-13 applies to Christie Eclipse Series, M RGB Series, Griffyn Series, and Sapphire 4K40-RGBH. Command `SNM+READ` sets the SNMP Read community name. Default name is `private`. The example sets the community to `public`.
- Source: https://www.christiedigital.com/globalassets/resources/public/020-103316-13-Christie-LIT-TECH-REF-TruLifePlus-API.pdf

## Christie Roadie 4K, D4K-60, and Mirage 4K serial APIs

- PEN: 25766.
- Roadie 4K technical reference 020-101691-02 says `SNM+READ` sets the password for SNMP notifications. Default password is `private`.
- D4K-60 technical reference 020-101258-05 prints the same `SNM+READ` default password `private`.
- Mirage 4K technical reference 020-101449-03 prints the same `SNM+READ` default password `private`.
- Source: https://www.christiedigital.com/globalassets/resources/public/020-101691-02-christie-lit-tech-ref-roadie-4k-serial-api.pdf
- Source: https://www.christiedigital.com/globalassets/resources/public/020-101258-05-christie-lit-tech-ref-d4k-serial-api.pdf
- Source: https://www.christiedigital.com/globalassets/resources/public/020-101449-03-christie-lit-tech-ref-m4k-serial-api.pdf

## Christie Jazz Series

- PEN: 25766.
- User manual 020-002122-03 describes SNMP Read Community as a plain-text password entered in the MIB browser. The fetched manual text does not print a default community. Do not copy the H Series or GS Series `private` default onto Jazz Series without a printed source.
- The official Jazz Series serial API URL for 020-103859-03 returned HTTP 404 in this pass. An earlier fetch of that document listed `NET+RSET 1` as resetting SNMP to defaults. That earlier fetch did not print an `SNM+READ` default.
- Source: https://www.christiedigital.com/globalassets/resources/public/020-002122-03-Christie-LIT-MAN-USR-Jazz-Series.pdf

## Sony VPL-PHZ61 and VPL-PHZ51

- PEN: 122.
- The VPL-PHZ61/PHZ51 help guide lists SNMP as a supported control protocol. Copied settings include Start SNMP Service, Community, Community name, Rights, and trap destinations. The fetched help guide does not print an SNMP community default.
- Advertisement and PJ Talk community factory default is `SONY`. Do not treat the PJ Talk community `SONY` as the SNMP community.
- A Manualzz copy of a Sony protocol manual supported-command list, headed for the VPL-FHZ80/F750HZ/F650HZ/PHZ61 series, lists SNMP UDP 161 with factory service state OFF. The official Sony support page for the PHZ61 protocol manual returned HTTP 403 from this environment, so that factory-OFF statement is cited from the Manualzz copy.
- Source: https://helpguide.sony.net/vpl/phz51/v1/en/print.pdf
- Source: https://cdn.assetserver.net/_assets/sony/pdf/vplphz61-manual.pdf
- Source: https://manualzz.com/doc/83506040/sony-vpl-phz61-manual

## Barco G60

- PEN: 12612.
- The official G60 user guide network-control section lists Crestron port 41794, Extron port 3023, PJLink v1.0 port 4352, AMX Device Discovery port 9131, Telnet port 3023, and HTTP port 80. The fetched section does not mention SNMP.
- Source: https://www.barco.com/manuals/R5910888/f0kx8dfvpl17.html

## Poly G7500 and Studio X snmp.enable default

- PEN: 13885.
- Poly VideoOS Configuration Parameter Reference Guide 4.1.0 says `snmp.enable` default is False. `snmp.community` default is `public`. SNMPv3 enable default is True. SNMP must be enabled before the other SNMP parameters can be configured.
- Source: https://kaas.hpcloud.hp.com/pdf-public/pdf_8740172_en-US-1.pdf

## BrightSign community parameters and example OID

- PEN: 43369.
- The roSnmpAgent page says that as of BrightSignOS 8.3.20, optional `ro_community` and `rw_community` parameters can be set when the object is created. The page does not print a factory community default.
- The same page uses example OID `1.3.6.1.4.1.26095.1.1.1.4.4.0`. IANA enterprise number 26095 is Canopus Co., Ltd., not BrightSign LLC. Do not classify a player from that example OID.
- Source: https://docs.brightsign.biz/develop/rosnmpagent

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
