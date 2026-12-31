# K2 SAN SNMP communities, GV Node CPU-ETH3, Selenio community recheck, X50 SNMP initials, and Evertz WebEASY login notes

SNMP identification notes for ServiceNow Discovery. Pull request #14 head `3c475f9b` was current before this commit. This commit does not change PR #14 files, Harris MIB files, Ross MIB files, RS MIB files, or `OID/README.md`.

## Grass Valley K2 SAN RAID and GigE switch

- PEN: 4947.
- The K2 SAN Installation and Service Manual dated 18 November 2010, page 160, says the RAID storage device is configured by default for the SNMP community name `public`. If site policy requires a different community name, the manual says to contact a Grass Valley representative. Network and SNMP settings are stored on the RAID controller module. A chassis with two controllers appears as two entities on the control network.
- The same manual page 65 says that if the operator uses the default SNMP community `public` for NetCentral monitoring, that community already has the RW permissions NetCentral requires. A unique community name is added with a command such as `snmp-server community K2 unrestricted`.
- Page 66 prints trap-host examples that use community `public`: HP 2900 `snmp-server host public 192.168.40.11` and HP 2910 `snmp-server host 192.168.40.11 public`.
- The earlier Grass Valley documentation host page for RAID SNMP settings returned HTTP 403. These community defaults come from the Manuals Directory copy of the K2 SAN manual.
- Source: https://www.manualsdir.com/manuals/796212/grass-valley-k2-summit-storage-area-network-installation.html?page=160
- Source: https://www.manualsdir.com/manuals/796212/grass-valley-k2-summit-storage-area-network-installation.html?page=65
- Source: https://www.manualsdir.com/manuals/796212/grass-valley-k2-summit-storage-area-network-installation.html?page=66

## Grass Valley GV Node CPU-ETH3

- PEN: 3872 is the Miranda / Grass Valley Canada enterprise already used for Densite notes. Confirm the live enterprise with a walk.
- The GV Node user manual v2.2 says the CPU-ETH3 card can function as an SNMP agent and send traps to designated targets. SNMP can be enabled only from the web page or the local control panel. After it is enabled, iControl can enter up to three trap manager IP addresses.
- The local menu path is SNMP OPTIONS, then SNMP AGENT with ENABLE or DISABLE, and SNMP TRAPS LIST to add or remove a trap manager IP address.
- The GV Node user guide says the MAC address is reported in the menu and cannot be changed there. That menu value was not published as an SNMP OID.
- The checked GV Node SNMP pages do not print a community string or a factory community default. Do not copy Kaleido or K2 community `public` onto CPU-ETH3.
- The Densite 3+ FR4 manual identifies CPU-ETH3 as Controller3 in iControl. The fetched FR4 pages do not print an SNMP community default.
- Source: https://www.manualslib.com/manual/1976833/Belden-Grass-Valley-Gv-Node.html?page=56
- Source: https://www.manualslib.com/manual/1976833/Belden-Grass-Valley-Gv-Node.html?page=58
- Source: https://manualzz.com/doc/65925625/grass-valley-gv-node-user-guide

## Selenio MCP1 and MCP3 community recheck

- PEN: 29286 for Imagine Communications. Older Leitch notes use PEN 3142.
- The MCP1 manual page 102 says SNMP Community String represents both read and write community strings. The checked page does not print a factory value for that string.
- The SEL-FR3 MCP3 frame manual, Edition B, May 2011, likewise says the SNMP Community String must match the MIB browser. The fetched text does not print a factory community.
- The DataMiner Selenio MCP3 connector defaults get and set communities to `public`. Those are connector defaults, not a printed frame factory default.
- Source: https://manualzz.com/doc/31755659/imagine-communications-selenio-mcp1-media-convergence-pla...
- Source: https://www.yumpu.com/en/document/view/18714869/sel-fr3-selenio-frame-installation-and-operation-bizninecom
- Source: https://docs.dataminer.services/connector/doc/Imagine_Communications_Selenio_MCP3.html

## Leitch / Harris X50 SNMP initials

- PEN: 3142.
- The X50 installation and operation manual version 4.0 says the default SNMP port is 161. Read Community and Write Community are separate fields. The manual does not print factory values for those communities.
- The System Description default is `Leitch SNMP Agent`. Trap destination port default is 162.
- The manual names `leitch.mib` and product-specific X50 MIB files. Public copies were not retrieved.
- Source: https://www.scribd.com/document/467600801/01-X50

## Evertz 7700FC serial login and 7800FC WebEASY login sources

- PEN: 6827.
- The 7700FC manual revision 1.4.7 says the serial login user name and password are both `customer`. That checked manual text does not print a WebEASY login.
- The 7800FC manual says the WebEASY login and password both default to `customer`. That remains the 7800FC manual default already recorded.
- Later Evertz product guides for cards reached through a 7800FC or 7801FC print a different WebEASY login. The 7881IRDA quick start and the 7880DM-LB manual say read/write login is `root` / `evertz`, and read-only login is `customer` / `customer`. Those guides describe the frame-controller web login used to reach the card. They do not replace the 7800FC manual statement without a firmware revision check.
- The 7700R8x8 manual page 51 says the FC WebEASY login defaults to `root` / `evertz`. The same manual says VistaLINK upgrade of the 7700R is available only through a 7800FC. Do not treat that login as a 7700FC serial default.
- Source: https://manualzz.com/doc/81139500/evertz-7700-series--7700fc-manual
- Source: https://evertz.com/resources/manuals/?id=109
- Source: https://evertz.com/resources/manuals/?id=106
- Source: https://evertz.com/resources/manuals/?id=105
- Source: https://www.manualslib.com/manual/2626677/Evertz-7700-Series.html

## Utah Scientific, Sierra Video Ponderosa, and TriCaster rechecks

- Utah Scientific PEN: 11434. The UTAH-100/UDS operations guide prints factory router IP `192.168.5.180` and panel IP `192.168.5.181`. Extracted guide text does not mention SNMP. The U-CON V4 guide shows an SNMP button and does not print a factory community.
- Sierra Video PEN: 22125. The Ponderosa 3G manual prints factory IP `192.168.1.200` and Telnet port 10001. Extracted manual text does not mention SNMP. The Sierra Video MFC-8300 manual uses `public` and `private` as community examples, which matches the existing MFC note.
- NewTek / Vizrt TriCaster: the December 2025 automation guide and the TriCaster remote-control article describe REST ports 80, 443, and 5952, and CharacterWorks TCP port 5951. Extracted text does not mention SNMP.
- Source: https://utahscientific.com/wp-content/uploads/2022/10/UTAH-100-UDS-Compact-Seriesf.pdf
- Source: https://utahscientific.com/wp-content/uploads/2022/10/UCONV4_OpsGuide.pdf
- Source: https://k.kramerav.com/downloads/manuals/ponderosa_manual.pdf
- Source: https://cms.vizrt.com/wp-content/uploads/2025/12/Automation-and-Integration-Guide.pdf
- Source: https://vizrt.my.site.com/knowledgebase/s/article/TriCaster-remote-control-port

## IRT passive-reserve MIB recheck

- The published IRT tree uses enterprise 19831. IANA 19831 is rbb Rundfunk Berlin Brandenburg. Do not treat 19831 as a current IRT assignment.
- oidref lists `dvbPassiveReserve` at `1.3.6.1.4.1.19831.1.1.1.3` from the IRT transmitter SMI comments. The passive-reserve MIB files named by EBU Tech 3323 were still not retrieved. The EBU MIB zip returned HTTP 403. oidref archive directory listing returned HTTP 403. mibbrowser.online returned HTTP 404 for `IRT-DVBT-PASSIVERESERVE-MIB`.
- The DataMiner IRT DVB-T TX connector defaults get community `public` and set community `private`. Those are connector defaults.
- RS MIB and OID files were not changed. Pull request #14 already stores the same IRT modules that are on main.
- Source: https://oidref.com/1.3.6.1.4.1.19831.1.1.1.3
- Source: https://tech.ebu.ch/files/live/sites/tech/files/shared/tech/tech3323.pdf
- Source: https://docs.dataminer.services/connector/doc/IRT_DVB-T_TX.html

## ServiceNow use

Use K2 RAID and K2 SAN switch community `public` only as the printed K2 SAN defaults. Do not apply those defaults to Densite CPU-ETH2 or GV Node CPU-ETH3. Do not classify a Selenio MCP frame from the DataMiner community default. Keep the 7800FC manual WebEASY login `customer` unless a walk or a matching firmware manual confirms the later `root` / `evertz` login.
