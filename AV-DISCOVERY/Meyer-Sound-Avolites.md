# Meyer Sound and Avolites

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## Meyer Sound GALAXY

- PEN: not confirmed in this pass
- Notes: The GALAXY programming guide documents a Control Plane server. Public summaries of that guide name ASCII control and OSC. No Meyer Sound SNMP MIB was found. Observium GALILEO-MIB is a Radlan switch MIB under enterprise 89 and is not a Meyer Sound module.
- Source: https://docs.meyersound.com/products/en/programming-guide---galileo-galaxy.html
- Source: https://mibs.observium.org/mib/GALILEO-MIB/

## Avolites Titan

- PEN: 45638, AVOLITES LTD
- Notes: The Titan network-port list for version 19 includes WebAPI on TCP 4430, Art-Net, sACN, CITP, and SLP. It does not list SNMP UDP 161 or 162. The Titan API returns software version from `/titan/get/System/SoftwareVersion`. No Titan SNMP MIB was found. The PEN registration alone does not show that a Titan console answers SNMP.
- Source: https://manual.avolites.com/docs/networking/ports-used-by-titan/
- Source: https://api.avolites.com/19.2/index.html

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. These products are documented for other control protocols. Add an SNMP classifier only after a walk shows that the unit answers SNMP.
