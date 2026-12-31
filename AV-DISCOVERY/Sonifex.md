# Sonifex

SNMP identification notes for ServiceNow Discovery. Every OID below is taken from the committed MIB or the cited source.

## RB-SD1IP silence detector

- PEN: 41871, Sonifex Ltd
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: `product` `1.3.6.1.4.1.41871.2.1.1`. The MIB description example is `Redbox FS82`.
- Serial OID: not defined in `SONIFEX-MIB`
- Firmware OID: `version` `1.3.6.1.4.1.41871.2.1.2`. The MIB description example is `V1.00`.
- MAC OID: not defined in `SONIFEX-MIB`
- Other useful OIDs: source select `1.3.6.1.4.1.41871.2.2.1`; input levels under `1.3.6.1.4.1.41871.2.3.2.1`; silence alarms under `1.3.6.1.4.1.41871.2.3.3`; GPI under `1.3.6.1.4.1.41871.2.3.5`. Traps start at `1.3.6.1.4.1.41871.2.4.1`.
- SNMP versions: the RB-SD1IP product page says SNMP V1 is implemented.
- Notes: The public firmware zip `SD1_IP_V1.27.zip` contains `RBSD1IP_MIB.mib`, module `SONIFEX-MIB`, last updated 2014-09-01. The committed copy is `S/Sonifex/SONIFEX-MIB.mib`. It passed `smilint -l 3` with a missing-revision warning only, compiled with pysmi, and `snmptranslate` resolved `product`, `version`, and `aleftAlarm`. The product handbook says the unit can generate SNMP traps for other non-networked hardware through its GPIO.
- Source: https://sonifex.co.uk/product/rb-sd1ip/
- Source: https://sonifex.co.uk/wp-content/uploads/products/RB-SD1IP/SD1_IP_V1.27.zip
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## AVN portals and commentator units

- PEN: 41871
- Notes: AVN portal and commentator-unit handbooks say the unit web UI downloads `SONIFEX-MIB` and `SONIFEX-GPIO-MIB`. Those handbooks print standard MIB-II OIDs `sysLocation` `1.3.6.1.2.1.1.6` and `sysContact` `1.3.6.1.2.1.1.4`. They say community `public` allows any SNMP master to query the device, and that a GPI state change sends a trap. Public copies of the AVN MIB files were not retrieved. The committed `SONIFEX-MIB` is the RB-SD1IP module and does not include the GPIO MIB named by the AVN handbooks.
- Source: https://sonifex.com/company/logos-images/handbooks/avn_portals.pdf
- Source: https://www.manualslib.com/manual/3672816/Sonifex-Avn-Cu1.html?page=46

## ServiceNow use

Classify RB-SD1IP from PEN 41871 after a walk confirms `product` or `version`. For AVN units, use the handbook MIB download from the device and do not assume the RB-SD1IP object tree.
