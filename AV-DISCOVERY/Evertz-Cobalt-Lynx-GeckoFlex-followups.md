# Evertz 500FC, Cobalt frame SNMP, Lynx RCT 5023-G, GeckoFlex 8900NET, and iControl GSM community notes

SNMP identification notes for ServiceNow Discovery. Pull request #14 head `ed53b7e9` was current before this commit. That branch stores Cobalt Digital MIB files and `OID/C/Cobalt Digital/OIDS.csv`. This commit does not change those files, Lynx MIB files, Grass Valley MIB files, or `OID/README.md`.

## Evertz 500FC

- PEN: 6827.
- The 500FC manual says the card is the SNMP gateway for VistaLINK cards in a 500FR frame and must be installed in slot 1.
- Factory default read-only community is `public`. Factory default read-write community is `private`.
- Trap setup stores a maximum of five destination IP addresses.
- The manual says the 500FC reports frame status, card insertion and removal counters, and the 500FC software version. Numeric OIDs were not printed.
- Source: https://evertz.com/resources/manuals/?id=24

## Evertz 570ITXE-HW-P60

- PEN: 6827.
- The DataMiner connector uses SNMP on port 161. Connector defaults are get `public` and set `private`. Those are connector defaults.
- The connector General page displays system description, uptime, system name, product serial number, MAC address, and temperature. Numeric OIDs for those fields were not printed.
- Source: https://docs.dataminer.services/connector/doc/Evertz_570ITXE-HW-P60.html

## Cobalt Digital frame SNMP and identity OIDs

- PEN: 29693.
- The Cobalt 8310 user manual says SNMP requires a license key from Cobalt Digital, quoted against the 8-character hardware ID. The agent accepts GET and SET on default port 161 using SNMP version 1 or SNMP version 2c. Read and write community strings and trap targets are configurable. The fetched page does not print factory community defaults.
- The OG3-FR manual says MFC-8322-N and MFC-8322-NS provide optional SNMP and that the license is requested with the 8-character hardware ID.
- B&H lists Cobalt `SNMP-OG3` as SNMP v1 and v2 control and monitoring for the MFC-oG3 network controller card.
- Pull request #14 stores `COBALT-HPF-9500-FC-MIB`. That module assigns `cobaltHPFProduct` `{ cobaltHPFProductEntry 3 }`, `cobaltHPFSoftwareRev` `{ cobaltHPFProductEntry 5 }`, and `cobaltHPFBoardSerial` `{ cobaltHPFProductEntry 8 }`. The pull request #14 OID index records those columns as `1.3.6.1.4.1.29693.2.1.2.1.3`, `1.3.6.1.4.1.29693.2.1.2.1.5`, and `1.3.6.1.4.1.29693.2.1.2.1.8`. The same index records `card9410SerialNumber` `1.3.6.1.4.1.29693.1.1.9410001.1.11.1.262` and `card9910SerialNumber` `1.3.6.1.4.1.29693.1.1.9910005.1.11.1.262`. Those MIB and OID files were not copied onto this branch.
- Source: https://www.manualsdir.com/manuals/65332/cobalt-networks-opengear-ps-8300.html?page=34
- Source: https://www.manualzz.com/doc/6656451/cobalt-digital-og3-fr-series-opengear-frame-user-manual
- Source: https://www.bhphotovideo.com/c/product/1740658-REG/cobalt_snmp_og3_snmp_v1_v2.html

## Lynx Technik RCT 5023-G

- PEN: 14755.
- The RCT 5023-G reference manual revision 1.4 says the server option supports SNMPv2 GET, SET, WALK, and traps. Default read community is `public`. Default write community is `private`. Those defaults can be changed with `SNMP_COMMUNITY_READ` and `SNMP_COMMUNITY_WRITE`.
- Trap targets are a list of IP addresses separated by a colon.
- The public MIB directory still lists 2234 files. File headers forbid copying, so the MIB files were not committed.
- Source: https://lynx-technik.com/wp-content/uploads/2025/01/LYNX_RCT5023-G_Manual_Rev1.4.pdf
- Source: https://download.lynx-technik.com/public/SNMP/

## Grass Valley GeckoFlex 8900NET

- PEN: 4947.
- The 8900NET v4.4.0 manual says modular MIB files are on `ftp://ftp.grassvalley.com/modular/MIB`. A listing of that FTP path from this environment failed.
- The same page lists frame traps for frame bus status, cover status, fan status, module health, and power supplies, plus 8900NET and media-module traps. Numeric OIDs were not printed.
- The 8972PX manual says that module needs a GeckoFlex frame with 8900NET software 4.2.0 or later and MIB version 2.0.0 from `ftp://ftp.grassvalley.com/modular/MIB/v2.0.0`. It names read/write controls Input Select and Switchback Strategy. Numeric OIDs were not printed.
- Source: https://www.manualsdir.com/manuals/795688/grass-valley-8900net-v440.html?page=33
- Source: https://www.manualsdir.com/manuals/795748/grass-valley-8972px.html?page=79

## iControl GSM community default

- PEN: 3872.
- The iControl 6.02 manual page for creating a GSM SNMP agent says the Community box default is `public`. Trap targets have a host, port, optional description, trap version, and trap number.
- Source: https://www.manualsdir.com/manuals/795986/grass-valley-icontrol-v602.html?page=422

## Ensemble Designs Avenue SNMP page recheck

- PEN: 19021.
- A fetch of `https://ensembledesigns.com/support/avenue-support/avenue-snmp/index.html` returned HTTP 500 again. No new numeric OID was recorded.
