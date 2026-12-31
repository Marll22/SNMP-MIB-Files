# d&b D40 SNMP firmware, 5D SNMP IP addressing, Yamaha MRX SNMP recheck, Crown CDi, and Observium 5601MSC attachment

SNMP identification notes for ServiceNow Discovery. Pull request #14 head `c950b9d0` was current before this commit. That branch indexed Liebert ENP modules and updated `OID/README.md`. This commit does not change those files, d&b MIB files, Evertz MIB files, or `OID/README.md`.

## d&b D40 and 40D

- PEN: 24898.
- D40/40D firmware release notes V1.02.07 say firmware V1.02.03, dated 08/2022, added SNMP support of basic monitoring functions. The notes do not print numeric OIDs or a community string.
- The D40 product page lists a DBAUDIO-MIB zip dated 24.08.2022. That module is already stored on this branch.
- The D40 reference manual version 1.7 dated 04/2025 and the D40 start-up manual version 1.6 do not mention SNMP in the fetched text. Use the firmware notes for the SNMP availability statement.
- Source: http://swupdate.dbaudio.com/net_update/Firmwares/40D_V1.02.07_Releasenotes.PDF
- Source: https://www.dbaudio.com/global/en/products/amplifiers/d40/
- Source: https://www.dbaudio.com/assets/products/downloads/manuals-documentation/electronics/dbaudio-reference-manual-d40-1.7-en.pdf

## d&b 5D start-up manual

- PEN: 24898.
- The 5D start-up manual version 1.3 says the dual Ethernet port enables remote control via the d&b Remote network and SNMP IP addressing, Auto DHCP+LL or Manual. The fetched manual does not print SNMP OIDs or a community string. The existing 5D row already points at the DBAUDIO-MIB zip.
- Source: https://www.dbaudio.com/assets/products/downloads/manuals-documentation/electronics/dbaudio-start-up-manual-5d-1.3-en.pdf

## Yamaha MRX7-D

- PEN: 1182.
- The MRX7-D owner's manual and the MRX setup manual fetched in this pass do not mention SNMP. The remote-control protocol specification documents TCP and RS-232C control. A secondary monitoring article claims SNMP v2c and community `public`. That claim is not used because the Yamaha manuals checked here do not print it.
- Source: https://www.fullcompass.com/common/files/27481-YamahaMRX7DOwnersManual.pdf
- Source: https://assets.touchboards.com/assets/1/26/YamahaMRX-Setup-Manual.pdf
- Source: https://manuals.plus/m/26b15fb6cbc3be7e9acfe9cf1c0d7db840427592877c495cf3fbdba53950578b.pdf

## Crown CDi DriveCore and Lab.gruppen C Series

- The CDi DriveCore operation manual fetched in this pass does not mention SNMP. DHCP is enabled by default. Control uses HiQnet Audio Architect.
- The Lab.gruppen C Series manual fetched again does not mention SNMP. Control uses NomadLink and the NLB 60E.
- Source: https://cdn.adiglobaldistribution.us/pim/Original/July-2026/NA_10022_5C_CDI4X300_User_Manual_1049900752_pdf.pdf
- Source: http://warehousesound.com/r/labgruppenC54X-C104X-C108X-C208Xmanual.pdf

## Allen & Heath IT manager note recheck

- The Allen & Heath IT managers article updated 30 March 2026 lists AH-Net, device discovery, external control, DHCP, HTTP, NTP, and SMTP. The fetched article does not list SNMP.
- Source: https://support.allen-heath.com/hc/en-gb/articles/37287399691409-Allen-Heath-for-IT-managers

## Observium OBS-5072

- Observium issue OBS-5072, resolved 2026-11-27, says vendor MIBs and an SNMP dump for the Evertz 5601MSC were attached. The public issue XML fetched in this pass did not include attachment links. The MIB files were not retrieved. The stored MSC5601-MIB remains the source already indexed on this branch.
- Source: https://jira.observium.org/browse/OBS-5072

## ServiceNow use

Classify a d&b D40 or 40D from the existing DBAUDIO-MIB objects only after a walk confirms PEN 24898, and confirm firmware is V1.02.03 or later before expecting the SNMP monitoring functions named in the release notes. Do not classify Yamaha MRX7-D, Crown CDi DriveCore, Lab.gruppen C Series, or Allen & Heath dLive as SNMP agents from the sources checked here.
