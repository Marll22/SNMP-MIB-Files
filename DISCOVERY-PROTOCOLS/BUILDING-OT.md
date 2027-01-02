# Building and OT discovery

Read-only discovery for building automation and industrial devices. These protocols can control equipment, so inventory should use only the discovery and identification requests below.

## BACnet/IP

- UDP 47808 (0xBAC0).
- A client broadcasts Who-Is. Matching devices answer with I-Am, which gives the device instance and address.
- Device instances are 0 to 4,194,302 and should be unique on the site.
- nmap `bacnet-info` reads Vendor ID, Vendor Name, Instance Number, Firmware, Application Software, Object Name, Model Name, Description and Location.

## KNXnet/IP

- Search Request to multicast 224.0.23.12, UDP 3671.
- Gateways answer with a Search Response that includes device information.

## Modbus

- Modbus TCP uses port 502.
- Function 43 (0x2B), MEI type 14 (0x0E), Read Device Identification, returns objects such as VendorName, ProductCode and MajorMinorRevision.
- nmap `modbus-discover` example: `Schneider Electric PM710 v03.110`.
