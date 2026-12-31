# Karrera public community, Kahuna recheck, Sony XVS SNMP initials, Ross switcher manuals, Ultrix community history, SX Pro and HView IP, K-Frame default IPs, and 5700MSC SNMP enable

SNMP identification notes for ServiceNow Discovery. Pull request #14 head `3c475f9b` was current before this commit. That branch updated Fortinet MIB and OID files and `OID/README.md`. This commit does not change those files, Nevion MIB or OID files, Ross MIB or OID files, Harris MIB files, or `OID/README.md`.

## Grass Valley Karrera community

- PEN: 4947.
- The Karrera Video Production Center Installation v4.1 manual page 270 says: if you are not using the `public` community, enter the name of the community to be used. Up to three trap destination IP addresses can be entered. SNMP configuration fields stay grayed out without a valid license.
- Source: https://www.manualsdir.com/manuals/796372/grass-valley-karrera-video-production-center-installation-v41.html?page=270

## Kahuna Maverik and Kahuna installation recheck

- PEN: 4947. IANA 49844 remains KAHUNA Ventures LLC.
- The Kahuna Maverik user manual Issue 8 Rev 2 extracted text does not mention SNMP. The Kahuna 9600 and 6400 installation manual Issue 9 Rev 3.4 extracted text also does not mention SNMP.
- Source: https://www.manualslib.com/manual/4253982/Belden-Grass-Valley-Kahuna-Maverik.html
- Source: https://wwwapps.grassvalley.com/docs/Manuals/switchers/kahuna_9600/13-06514-040_Kahuna_Makerik_9600_and_6400_Installation_Manual_Iss_9_Rev_3.4.pdf

## Sony XVS ST2110 SNMP initials

- PEN: 122.
- The XVS-9000-C service manual page 44 says SNMP settings are on the ST2110 IP video interface board web menu SNMP tab, and that the option license must be enabled.
- Page 45 prints SNMP agent port range 0 to 65535 with initial value 161. Community name initial value is `public`. Version choices are V1 & V2C, with initial value V2C. The fetched page lists Enable and Disable, and the extracted text does not preserve which choice is the initial value.
- No MIB filename or numeric OID was printed.
- Source: https://www.manualslib.com/manual/2908844/Sony-Xvs-9000-C.html?page=44
- Source: https://www.manualslib.com/manual/2908844/Sony-Xvs-9000-C.html?page=45

## Ross Ultrix Acuity and Carbonite 15.7

- PEN: 27399.
- The Ultrix Acuity 15.0b Setup Manual extracted text does not mention SNMP or port 161.
- The Carbonite 15.7 User Manual extracted text does not mention SNMP.
- Ultrix release notes version 6.2.0 say that as of v5.2.0 the default SNMP community name for factory installation was updated to `ultricore` from `public`. The current Ultrix user guide still prints default community `ultricore`.
- Pull request #14 already changes Ross MIB and OID files.
- Source: https://documentation.rossvideo.com/files/Manuals/Production%20Switchers/Ultrix%20Acuity/Manuals/Ultrix-Acuity-Setup%284842DR-120%29.pdf
- Source: https://documentation.rossvideo.com/files/Manuals/Production%20Switchers/Carbonite/Manuals/Carbonite-Manual(4802DR-110).pdf
- Source: https://documentation.rossvideo.com/files/Release%20Notes%20(ARCHIVED%20DO%20NOT%20USE)/Ultrix/Ultrix%20Release%20Notes%20Version%206_2_0.pdf

## Imagine Platinum SX Pro and HView IP

- PEN: 29286 for Imagine Communications. Older Leitch notes use PEN 3142. Confirm the enterprise with a walk.
- The Platinum SX Pro manual says SNMP is configured in Designer under Hardware Configuration, SNMP. Fields are RW Community, Subnet Mask, Trap Destination IP, and Traps Enabled or Disabled. The fetched procedure does not print a factory RW Community value. Third-party setup names `leitch.mib`, `ccsAlarm.mib`, `ZANDAR-ARM-MIB.txt`, and `MULTIVIEWERSYSTEM.mib`. Public copies were not retrieved. DataMiner connector communities `public` and `private` are connector defaults.
- The HView IP manual prints default IP addresses `192.168.100.250` for ENET 1 and `192.168.100.251` for ENET 2. The Windows SNMP trap procedure says the community name is usually `Public`. Named MIB files are `leitch.mib`, `ccsAlarm.mib`, `IPMULTIVIEWERSYSTEM.mib`, `IPMULTIVIEWERMODULE.mib`, and `IPPIP.mib`.
- Source: https://manualzz.com/doc/44338190/imagine-communications-platinum-sx-pro-multiviewer--plati...
- Source: https://manualzz.com/doc/28067944/imagine-communications-platinum-sx-pro-hview-ip-multiview...
- Source: https://docs.dataminer.services/connector/doc/Imagine_Communications_SX_Pro_Multiviewer_Technical.html

## K-Frame default IP addresses

- PEN: 4947.
- The K-Frame Installation Planning Guide table of factory default IP addresses prints Video Processor CPU `192.168.0.170`, Image Store CPU `192.168.0.171`, Control Panel Surface 1A `192.168.0.173`, and gateway `192.168.0.1`. Subnet mask is `255.255.255.0`. These are network defaults, not SNMP communities. The earlier K-Frame manual example URL `http://192.168.1.170` is a different address from this factory default.
- Source: https://wwwapps.grassvalley.com/docs/Planning_Guides/switchers/kayenne/071-8875-04_K-FrameIPG.pdf

## Evertz 5700MSC SNMP enable

- PEN: 6827.
- The 5700MSC quick start guide says both GigE 1 and GigE 2 are used for SNMP monitoring and control. SNMP is disabled by default. The engineering menu password default is `5700`. SNMP is enabled through SNMP Ctl. Trap addresses must be assigned for VistaLINK Pro. The guide says to contact Evertz customer service if a MIB is required. Factory community strings were not printed.
- Source: https://manualzz.com/doc/62011242/evertz-5700msc-quick-start-manual
