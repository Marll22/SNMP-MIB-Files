# InFocus IN5124 community field, ViewSonic PJD7820HD without LAN, and BenQ, Optoma, Knoll, and Acer rechecks

SNMP identification notes for ServiceNow Discovery. Pull request #14 head `2cf53b37` was current before this commit. This commit does not change PR #14 files or `OID/README.md`.

## InFocus IN5122 and IN5124

- PEN: 33790.
- The IN5122/IN5124 network guide documents SNMP sysLocation, sysContact, SNMP port enable, trap address, and a community name field. A network restart is required after the community name changes. The fetched guide does not print a factory community name.
- Source: https://manualzz.com/doc/13876085/infocus-in5120-in5122--in5124-projector-network-guide

## ViewSonic PJD7820HD

- The PJD7820HD user guide specifications list LAN as N/A. Control is RS-232 and USB. The fetched guide text does not mention SNMP. The PJL6233 community default does not apply to this model.
- Source: https://pdf.myprojectorlamps.com/projector-manuals%2Fpdf%2FVIEWSONIC%2FPJD7820HD.pdf

## BenQ MH733, Optoma ZH406, Knoll HDO2200, and Acer

- The BenQ M73 series network guide for MH733 documents web control and PJLink. The fetched guide text does not mention SNMP.
- The Optoma ZH406 manual lists Crestron, Extron, PJLink, AMX discovery, Telnet port 23, and HTTP port 80. The fetched manual text does not mention SNMP.
- The Knoll HDO2200 manual describes LAN control, Crestron fields, and a web page. The fetched manual text does not mention SNMP.
- The Acer projector user guide fetched in this pass lists LAN status, MAC address, and web login. The fetched text does not mention SNMP. The existing Acer LAN Application Guide row already records that SNMP is not listed.
- Source: https://esupportdownload.benq.com/esupport/PROJECTOR/UserManual/MH733/NG_EN_210428143533.pdf
- Source: https://www.optomaeurope.com/ContentStorage/Documents/0175fd81-4bd3-4d6b-af58-ec173e7659a0.pdf
- Source: https://www.manualslib.com/manual/515288/Knoll-Dlp-Hdo2200.html
- Source: https://global-download.acer.com/GDFiles/Document/User%20Manual/User%20Manual_Acer_4.0_A_A.pdf?acerid=638025399415805884
