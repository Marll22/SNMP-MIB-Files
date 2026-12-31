# Extron

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## DXP 88 HD 4K

- PEN: 18026
- sysObjectID: 1.3.6.1.4.1.18026.1.2.5
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: none recorded
- SNMP versions: BMC Helix Discovery classifies this model as SNMPManagedDevice with an exact sysObjectID match. Netdata metadata uses the same sysObjectID.
- Notes: https://docs.helixops.ai/bin/IT-Operations-Management/Discovery/BMC-Discovery/Configipedia/What-you-can-discover/Supported-SNMP-Devices/Extron-Electronics/
- Source: None

## DTP CrossPoint 4K series

- PEN: 18026
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: No public Extron MIB file was found. The DTP CrossPoint 4K manual documents SNMP as MIB-II and SNMPv2 on UDP 161. The OID tables in that manual are SIS object IDs, not SNMP OIDs.
- SNMP versions: SNMPv2
- Notes: Toolbelt SNMP controls can enable or disable SNMP and set contact, location, and community.
- Source: https://media.extron.com/public/download/files/userman/68-2368-02_R.pdf

## NAV series

- PEN: 18026
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: none recorded
- SNMP versions: not published in the sources checked
- Notes: The NAV ports-and-protocols guide lists encoder and NAVigator services and does not list UDP 161 or SNMP.
- Source: https://media.extron.com/public/download/files/userman/68-3596-01F-NetworkPorts-Protocols-and-License.pdf

## VN-Matrix

- PEN: 18026
- Notes: A VN-Matrix firmware note says the SNMP object identifier was changed to Extron OID 18026. The note does not publish a numeric sysObjectID or a serial OID.
- Source: https://kipdf.com/vnm-recorder-new-firmware-revision-vnrecorderv520targz-introduction_5b151ba77f8b9a35598b4605.html

## SME 100 and VN-Matrix 200/300 communities

- PEN: 18026
- Notes: The SME 100 user guide says the default community name is `public`, and SIS defaults are public `public` and private `private`. Supported objects are read-only MIB-II. VN-Matrix 200 and VN-Matrix 300 manuals say the community string defaults to `public`. SNMPv3 uses the administrator password, default `admin`, padded to eight characters as `adminadm`.
- Source: https://www.manualsdir.com/manuals/312203/extron-electronics-sme-100-user-guide.html?page=93
- Source: https://www.manualsdir.com/manuals/312462/extron-electronics-vn-matrix-200-series-vnc-200-dvi-vne-200-dvi-vnd-200-dvi.html?page=96

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.

## VN-Matrix 250 community

- PEN: 18026
- Notes: The VN-Matrix 250 series manual says the SNMP Community field is set to `public` by default. A numeric sysObjectID was not printed on the fetched excerpt.
- Source: https://www.manualslib.com/manual/1546538/Extron-Electronics-Vn-Matrix-250-Series.html

## DMP 128 Plus

- PEN: 18026
- Notes: User guide 68-2826-01 says SNMP Access default is Disabled. Resetting the read-only community prints `SnmpP*public`. The Object ID tables in that guide are SIS DSP object IDs, not SNMP OIDs.
- Source: https://media.extron.com/public/download/files/userman/dmp_128_plus_68-2826-01_N.pdf

## DMP 128 FlexPlus

- PEN: 18026
- Notes: User guide 68-3428-01 Rev. F says SNMP Access default is Disabled. Resetting the read-only community prints `SnmpP*public`.
- Source: https://media.extron.com/public/download/files/userman/dmp_128_flexplus_68-3428-01_F.pdf

## DMP 64 Plus

- PEN: 18026
- Notes: User guide 68-3291-01 Rev. G says SNMP Access default is Disabled. Resetting the read-only community prints `SnmpP * public`.
- Source: https://media.extron.com/public/download/files/userman/dmp_64_plus_68-3291-01_G.pdf

## SMP 300 Series and NAV E 101

- PEN: 18026
- Notes: SMP 300 Series guide 68-2238-01 Rev. R says the public community default is `public` and SNMP access default is Off. The fetched Rev. R text does not print a private community default. The NAV E 501 and NAV E 101 user guide text does not mention SNMP.
- Source: https://media.extron.com/public/download/files/userman/smp_300_series_68-2238-01_R.pdf
- Source: https://media.extron.com/public/download/files/userman/68-2751-01_D_NAV-E-501_101.pdf
