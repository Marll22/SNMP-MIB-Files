# beyerdynamic, Listen Technologies, and Williams AV

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources.

## beyerdynamic Unite chargers

- PEN: 49802
- SNMP versions: product pages for Unite CDS-4/2 and CC-24P say network communication uses SNMPv3 with password protection
- Notes: Unite Manager is the documented monitoring and configuration application. No public beyerdynamic MIB or numeric private OID was found on the downloads pages checked.
- Source: https://polar.uk.com/beyerdynamic-unite-cds-42-cockpit-desktop-charger
- Source: https://www.huss-licht-ton.de/product_info.php/en/Beyerdynamic-Unite-CC-24P-Charging-Case/info/38859.html

## Listen Technologies Auri

- PEN: no Listen Technologies organization was found in the IANA enterprise file checked
- Notes: Auri Manager documents mDNS discovery, UDP control, TFTP firmware update, and RTP audio. The third-party API uses UDP 54666. SNMP is not listed in those manuals.
- Source: https://www.listentech.com/docs/auri-manager-software-manual/
- Source: https://www.listentech.com/wp-content/uploads/2025/09/Auri-Third-Party-Control-API-Customer-Documentation_clean.pdf

## Williams AV

- PEN: no Williams AV or Williams Sound organization was found in the IANA enterprise file checked
- C7-2N: a distributor listing describes the networked C7-2 as an Ampetronic MultiLoop driver with SNMP fault alerts. Use the Ampetronic notes until a Williams-branded SNMP walk is published.
- PPA T45 NET / FM 458 NET: the user manual documents browser control with default login `admin` / `admin`. SNMP is not mentioned.
- Infinium: the controller manual documents a REST API. SNMP is not mentioned.
- Source: https://www.adiglobaldistribution.us/product/WS-C72SYS1
- Source: https://williamsav.com/wp-content/uploads/2020/04/ppa_t45_net_d_manual_en.pdf
- Source: https://williamsav.com/wp-content/uploads/2025/08/MAN-297C-Infinium-Controller-Transmitter-BA-CT1.pdf

## ServiceNow use

Probe beyerdynamic Unite chargers with SNMPv3 only after credentials are known. Do not add SNMP classifiers for Auri or Williams FM transmitters from the sources checked.
