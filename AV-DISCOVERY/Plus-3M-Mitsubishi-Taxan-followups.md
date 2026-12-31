# Plus U7-137SF network manual, 3M X62w SNMP setup, Mitsubishi XD8100, and Taxan PJLink rechecks

SNMP identification notes for ServiceNow Discovery. Pull request #14 head `2cf53b37` was current before this commit. This commit does not change PR #14 files or `OID/README.md`.

## Plus U7-137SF

- The U7-137SF Image Viewer / Network manual describes network presentation, remote controller use, network settings, and a network password. The fetched manual text does not mention SNMP.
- The U7-132SF/U7-132hSF user manual says wired LAN is a U7-137SF function. That user manual text also does not mention SNMP.
- Christie community defaults are not applied to these Plus manuals.
- Source: https://neurophysics.ucsd.edu/Manuals/Plus%20Vision/U7-137SF_man_Net_E.pdf
- Source: https://www.audiogeneral.com/Plus/U7-132hSF/U7-132hSF_user_manual.pdf

## 3M X62w

- PEN: 686 is registered to 3M/MMM. That registration is not by itself a projector sysObjectID.
- The X62w network function manual page says SNMP is configured in the web UI. Port Settings opens the SNMP port and sets the trap address. Security Settings sets the community name. A network restart is required after the community name changes. The fetched page does not print a factory community name.
- Source: https://www.manualsdir.com/manuals/231683/3m-multimedia-projector-x62w.html?page=70

## Mitsubishi XD8100U and LAN Control Utility

- PEN: 409 is Mitsubishi Electric Corporation. The existing FL7000U row already records that the fetched FL7000U manual does not mention SNMP.
- The XD8100U user manual and the LAN Control Utility manuals for XD8100U and XD700U describe ProjectorView, Telnet, email alerts, and PJLink. The fetched texts do not mention SNMP. ProjectorView default password is `admin` in the XD700U LAN Control Utility manual. That is a web password, not an SNMP community.
- Source: https://tools.clevertouch.com/UploadedDownloads/1600013%20user%20manual.pdf
- Source: https://www.mitsubishielectric.com.hk/uploads/download/doc/ib/233.pdf
- Source: https://res.cloudinary.com/iwh/image/upload/q_auto,g_center/assets/1/26/Documents/Mitsubishi/XD700U/xd700u_doc_3.pdf

## Taxan KG-PH1001X and KG-PH201WX

- The KG-PH1001X/KG-PH1002WX manual describes LAN settings, a default IP of `192.168.1.2`, and email alerts. The fetched manual text does not mention SNMP.
- The KG-PH201WX/KG-PH202X setup manual describes PJLink Class 1 and factory IP `192.168.150.2`. The fetched setup manual text does not mention SNMP.
- Source: https://www.manualslib.com/manual/3772074/Taxan-Kg-Ph1001x.html
- Source: https://paperzz.com/doc/5816708/--taxan%E3%83%97%E3%83%AD%E3%82%B8%E3%82%A7%E3%82%AF%E3%82%BF%E3%83%BC
