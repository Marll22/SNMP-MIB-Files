# Symetrix, Yamaha audio, and ETC

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## Symetrix

- Notes: Radius and Edge control uses TCP or UDP port 48631. Server D100 SNMP is documented through the HPE iLO management port, not as a Symetrix DSP MIB. No Symetrix DSP MIB was found.
- Source: https://composer-docs.symetrix.co/control/reference-topics/control-protocol/CP_General_Notes.html
- Source: https://composer-docs.symetrix.co/software/toolkit/site-view/units/dsp-hardware/server-d100-software/Server_D100_SNMP.html

## Yamaha audio processors

- PEN: 1182 is Yamaha Corporation. yamahaUC is { yamaha 4 } in YAMAHA-SMI.
- Notes: Yamaha publishes private MIBs for RT routers and SW switches. The downloaded yamaha-product MIB text checked in this pass did not name MTX, DME, or MRX products. The MTX/MRX/XMV/EX remote-control protocol uses TCP 49280. `devinfo productname` returns the product name, `devinfo serialno` returns the serial number, and `devinfo version` returns the firmware version. A third-party monitoring page claims SNMPv2c health monitoring for DME and MRX but does not publish OIDs. Yamaha SWX switch manuals document ENTITY-MIB `entPhysicalSerialNum`; those switch manuals were not used as MTX serial evidence. No Yamaha audio MIB was added.
- Source: https://www.rtpro.yamaha.co.jp/RT/docs/mib/index.php
- Source: https://usa.yamaha.com/files/download/other_assets/5/1343735/200330_mtx_mrx_xmv_ex_rcps_v400_rev14_en.pdf

## ETC

- PEN: 4159
- Notes: ETC community posts say Sensor+/CEM+ and Eos do not provide SNMP. CEM+ exposes status.sts XML from the web interface. Paradigm documents BACnet. Mosaic documents an HTTP API. No ETC SNMP MIB was found.
- Source: https://community.etcconnect.com/power_controls_and_distribution/f/sensor-and-matrix-dimming-systems/23701/sensor-systems---snmp-third-party-monitoring-support
- Source: https://etc-mosaic-controller-api.readthedocs.io/en/v12/http-api/index.html

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.

## Prism 0x0

- Notes: The Prism 0x0 Composer help page documents Ethernet control, ARC-WEB, and a published ASCII control protocol. The fetched page does not mention SNMP.
- Source: https://composer-docs.symetrix.co/hardware/dsp-hardware/Prism_0x0_Hardware.html
