# Panasonic AW-UE150 SNMPv3 defaults, K2 client SNMP setup, Nucleus discovery community, and camera SNMP rechecks

SNMP identification notes for ServiceNow Discovery. Pull request #14 head `3c475f9b` was current before this commit. This commit does not change PR #14 files, Panasonic MIB files, or `OID/README.md`.

## Panasonic AW-UE150

- PEN: 258.
- The AW-UE150 operating instructions say SNMP factory setting is Off. The manual describes SNMPv3 user name, authentication, encryption, and password. It does not describe an SNMPv1 or SNMPv2c community string.
- Factory authentication is MD5. Factory encryption is DES. That differs from the AW-UE160 note, which records factory authentication SHA1 and factory encryption AES.
- TSL5.0 port factory setting is 62000. That is a tally port, not an SNMP port.
- PASS `UE160_mibs.zip` dated 2023-08-29 and `mibs 1.zip` dated 2021-01-26 were downloaded again at 2026-12-31 15:19 UTC. Both still contain standard IETF, Net-SNMP, and UCD modules only. No Panasonic private camera MIB was in either zip.
- Source: https://pro-av.panasonic.net/manual/pdf/AW-UE150P.PJ.E.EJ_full(DVQP1812TA)_E.pdf
- Source: https://eww.pass.panasonic.co.jp/pro-av/support/content/guide/DEF/UE160_mibs.zip
- Source: https://eww.pass.panasonic.co.jp/pro-av/support/content/guide/DEF/mibs%201.zip

## Grass Valley K2 client SNMP setup

- PEN: 4947.
- The K2 SAN Installation and Service Manual dated 02 February 2012, page 231, says the K2 client Windows administrator password defaults to `adminK2`.
- Page 232 says to configure SNMP properties so the trap destination points to the NetCentral server PC, using standard Windows procedures. That page does not print a client community string.
- The K2 System Guide v9.0 page 257 names K2 client MIBs `gvg-reg.mi2`, `gvg-element.mi2`, `gvg-prod.mi2`, `gvg-drs.mi2`, `gvg-tcm.mi2`, and `gvg-manclient.mi2`. It also names Microsoft `RFC1213-MIB`, `HOST-RESOURCES-MIB`, `LanMgr-Mib-II-MIB`, and `SUPERMICRO-SMI`. Public copies of the Grass Valley client MIB files were not retrieved. The Grass Valley documentation host still returns HTTP 403.
- Source: https://www.manualsdir.com/manuals/796197/grass-valley-k2-summit-3g-10gv2-storage-area-network-installation-v81.html?page=231
- Source: https://www.manualsdir.com/manuals/796197/grass-valley-k2-summit-3g-10gv2-storage-area-network-installation-v81.html?page=232
- Source: https://www.manualsdir.com/manuals/796163/grass-valley-k2-system-guide-v90.html?page=257

## Imagine Communications Nucleus discovery default

- PEN: 29286.
- The Nucleus SNMP Device Control manual says the discovery Read Community default is `Public` and the default port is 161. Those are manager discovery defaults. They are not a printed device factory community.
- Source: https://manualzz.com/doc/6472429/imagine-communications-nucleus-snmp-device-control-option...

## Camera manuals without SNMP

- Sony BRC-X400 operating instructions extracted text does not mention SNMP. The CGI guide prints default IP `192.168.0.100`.
- Sony HXC-FB80 operating instructions extracted text does not mention SNMP.
- Grass Valley LDX 100 user's guide revision 2020-12-24 extracted text does not mention SNMP. Control uses C2IP, Camera Connect, and NMOS.
- Do not classify these cameras from the Sony SNC network-camera sysObjectID `1.3.6.1.4.1.122.8501` or from the Panasonic PTZ SNMPv3 notes.
- Source: https://cdn.assetserver.net/_assets/sony/pdf/brcx400-manual.pdf
- Source: https://pro.sony/support/res/manuals/4734/fdb29413ea543ae81f857384068fab05/47344011M.pdf
- Source: https://manuals.plus/m/9a15adc1d49a6717afed0765b477e42e496790847ac604190741080d4b494b64.pdf

## ServiceNow use

Enable SNMPv3 on an AW-UE150 before polling, and do not reuse the AW-UE160 factory authentication defaults. Configure K2 client trap destinations in Windows, and use the K2 SAN RAID and switch community `public` only for those SAN devices. Treat Nucleus `Public` as a discovery default until a device source prints the same value.
