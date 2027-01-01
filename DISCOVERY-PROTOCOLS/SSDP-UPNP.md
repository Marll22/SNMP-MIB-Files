# SSDP and UPnP (UDP 1900)

[Back to overview](README.md)

## Discovery

- IPv4 multicast `239.255.255.250`, UDP `1900`. IPv6 uses `FF02::C` (link-local), `FF05::C` (site-local) and `FF0E::C` (global).
- Controllers send an `M-SEARCH` from an ephemeral port. Devices reply by unicast to the sender.
- Devices also send `NOTIFY` advertisements to the multicast group: `NTS: ssdp:alive`, `ssdp:byebye` and `ssdp:update`.
- Follow the `LOCATION` URL with an HTTP GET to retrieve the device description XML, which contains the manufacturer and model fields used for classification.

## Example packets

Search from SoCo:

```http
M-SEARCH * HTTP/1.1
HOST: 239.255.255.250:1900
MAN: "ssdp:discover"
MX: 1
ST: urn:schemas-upnp-org:device:ZonePlayer:1
```

Lines are terminated by CRLF, and the message ends with a blank line.

Sonos response recorded by SoCo, with its redactions:

```http
HTTP/1.1 200 OK
CACHE-CONTROL: max-age = 1800
EXT:
LOCATION: http://***.***.***.***:1400/xml/device_description.xml
SERVER: Linux UPnP/1.0 Sonos/26.1-76230 (ZPS3)
ST: urn:schemas-upnp-org:device:ZonePlayer:1
USN: uuid:RINCON_B8*************00::urn:schemas-upnp-org:device:ZonePlayer:1
X-RINCON-BOOTSEQ: 3
X-RINCON-HOUSEHOLD: Sonos_7O********************R7eU
```

Advertisement format (schematic):

```http
NOTIFY * HTTP/1.1
HOST: 239.255.255.250:1900
CACHE-CONTROL: max-age=1800
LOCATION: http://<device-ip>:<port>/<description>.xml
NT: upnp:rootdevice
NTS: ssdp:alive
SERVER: <os>/<version> UPnP/1.0 <product>/<version>
USN: uuid:<device-uuid>::upnp:rootdevice
```

## Headers and description fields

| Field | Where | Use |
| --- | --- | --- |
| ST | Search request and response | Search target: ssdp:all, upnp:rootdevice, a device UUID, or a device/service URN. |
| NT / NTS | NOTIFY | Notification type and subtype (alive, byebye, update). |
| USN | Responses and NOTIFY | Unique service name, usually uuid:<UDN>, optionally followed by :: and the advertised type. |
| SERVER | Responses and NOTIFY | Operating system, UPnP version and product/version. Useful as a supporting fingerprint. |
| LOCATION | Responses and alive NOTIFY | URL of the root device description. |
| CACHE-CONTROL | Responses and alive NOTIFY | Advertisement lifetime. |
| BOOTID.UPNP.ORG | Optional extension | Changes with device restarts and updates. |
| deviceType, manufacturer, modelName, modelNumber | Device description XML | Main classification fields. Also collect friendlyName, serialNumber, UDN and presentationURL. |
| deviceList / serviceList | Device description XML | Embedded devices and services. The root device may have a different type from the embedded renderer or server. |

A Denon description is saved at [REFERENCE/denon-marantz/denonavr/AVR-X1600H_upnp.xml](REFERENCE/denon-marantz/denonavr/AVR-X1600H_upnp.xml). Its root device is `urn:schemas-denon-com:device:AiosDevice:1`, with an embedded `MediaRenderer:1`.

## SSDP fingerprints

| Manufacturer | Product family | Identifier | Notes | Source |
| --- | --- | --- | --- | --- |
| Generic | UPnP | `ssdp:all` | Search for all devices and services; each device may return several responses. | [source](<https://upnp.org/specs/arch/UPnP-arch-DeviceArchitecture-v1.1.pdf>) |
| Generic | UPnP | `upnp:rootdevice` | Search for root UPnP devices. | [source](<https://upnp.org/specs/arch/UPnP-arch-DeviceArchitecture-v1.1.pdf>) |
| Generic | UPnP | `ssdp:alive` | Device available. | [source](<https://upnp.org/specs/arch/UPnP-arch-DeviceArchitecture-v1.1.pdf>) |
| Generic | UPnP | `ssdp:byebye` | Device leaving the network. | [source](<https://upnp.org/specs/arch/UPnP-arch-DeviceArchitecture-v1.1.pdf>) |
| Generic | UPnP | `ssdp:update` | Device advertisement updated. | [source](<https://upnp.org/specs/arch/UPnP-arch-DeviceArchitecture-v1.1.pdf>) |
| Sonos | ZonePlayers | `urn:schemas-upnp-org:device:ZonePlayer:1` | Targeted Sonos search. SoCo additionally checks that the response contains "Sonos". | [source](<https://github.com/SoCo/SoCo/blob/3a126d17ae57e1f92b918086dfeadb937c5fd5b3/soco/discovery.py>) |
| Sonos | ZonePlayers | `SERVER: Linux UPnP/1.0 Sonos/<version> (<model>)` | Example: Linux UPnP/1.0 Sonos/26.1-76230 (ZPS3). | [source](<https://github.com/SoCo/SoCo/blob/3a126d17ae57e1f92b918086dfeadb937c5fd5b3/soco/discovery.py>) |
| Sonos | ZonePlayers | `uuid:RINCON_<MAC>01400` | Player identifier; MAC address without separators. | [source](<https://raw.githubusercontent.com/Dicklesworthstone/frankensonos/main/docs/PROTOCOL.md>) |
| Sonos | ZonePlayers | `X-RINCON-HOUSEHOLD` | Sonos household identifier. | [source](<https://github.com/SoCo/SoCo/blob/3a126d17ae57e1f92b918086dfeadb937c5fd5b3/soco/discovery.py>) |
| Sonos | ZonePlayers | `X-RINCON-BOOTSEQ` | Boot sequence. | [source](<https://github.com/SoCo/SoCo/blob/3a126d17ae57e1f92b918086dfeadb937c5fd5b3/soco/discovery.py>) |
| Sonos | ZonePlayers | `http://<device>:1400/xml/device_description.xml` | Standard Sonos UPnP device description. | [source](<https://github.com/SoCo/SoCo/blob/3a126d17ae57e1f92b918086dfeadb937c5fd5b3/soco/discovery.py>) |
| Sonos | ZonePlayers | `Sonos, Inc.` | manufacturer element in the device description. | [source](<https://github.com/SoCo/SoCo/blob/3a126d17ae57e1f92b918086dfeadb937c5fd5b3/tests/test_core.py>) |
| Sonos | ZonePlayers | `serialNum` | Sonos description uses serialNum; standard UPnP serialNumber may be absent. | [source](<https://github.com/SoCo/SoCo/blob/3a126d17ae57e1f92b918086dfeadb937c5fd5b3/tests/test_core.py>) |
| Sonos | ZonePlayers | `urn:schemas-sonos-com:service:Queue:1` | Sonos-specific UPnP service. | [source](<https://raw.githubusercontent.com/Dicklesworthstone/frankensonos/main/docs/PROTOCOL.md>) |
| Denon | HEOS | `urn:schemas-denon-com:device:ACT-Denon:1` | Vendor-documented HEOS discovery search target; HEOS CLI is TCP 1255. | [source](<https://www.marantz.com/on/demandware.static/-/Library-Sites-marantz_europe_shared/default/dw882a14f2/archive-downloads/heos_cli_protocol_specification_290616.pdf>) |
| Denon | HEOS / AIOS AV receivers | `http://www.dmglobal.com` | DMH namespace in Device description; examples include DMH:X_WebAPIPort. | [source](<https://github.com/ol-iver/denonavr/blob/a8209c44f036661b2ec3e908510464f7904263a2/tests/xml/AVR-X1600H_upnp.xml>) |
| Denon | AV receivers | `http://<device>:8080/description.xml` | Fallback description URL. | [source](<https://github.com/ol-iver/denonavr/blob/a8209c44f036661b2ec3e908510464f7904263a2/denonavr/const.py>) |
| Denon | AV receivers (2016 and later) | `http://<device>:60006/upnp/desc/aios_device/aios_device.xml` | Fallback description URL. | [source](<https://github.com/ol-iver/denonavr/blob/a8209c44f036661b2ec3e908510464f7904263a2/denonavr/const.py>) |
| Denon | AV receivers | `/goform/Deviceinfo.xml` | Additional receiver information endpoint. | [source](<https://github.com/ol-iver/denonavr/blob/a8209c44f036661b2ec3e908510464f7904263a2/denonavr/const.py>) |

## Home Assistant SSDP matching rules

Every condition in a row must match. `st` and `nt` refer to SSDP headers; the other fields come from the device description.

| Manufacturer | Product family | Identifier | Source |
| --- | --- | --- | --- |
| ARCAM | Arcam FMJ Receivers | `deviceType=urn:schemas-upnp-org:device:MediaRenderer:1 ; manufacturer=ARCAM` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/arcam_fmj/manifest.json>) |
| Axis | Axis | `manufacturer=AXIS` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/axis/manifest.json>) |
| Sony | Sony Bravia TV | `manufacturer=Sony Corporation ; st=urn:schemas-sony-com:service:ScalarWebAPI:1` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/braviatv/manifest.json>) |
| Control4 | Control4 | `st=c4:director` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/control4/manifest.json>) |
| Dresden Elektronik | deCONZ | `manufacturer=Royal Philips Electronics ; manufacturerURL=http://www.dresden-elektronik.de` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/deconz/manifest.json>) |
| Denon | Denon AVR Network Receivers | `deviceType=urn:schemas-upnp-org:device:MediaRenderer:1 ; manufacturer=Denon` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/denonavr/manifest.json>) |
| Denon | Denon AVR Network Receivers | `deviceType=urn:schemas-upnp-org:device:MediaRenderer:1 ; manufacturer=DENON` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/denonavr/manifest.json>) |
| Denon | Denon AVR Network Receivers | `deviceType=urn:schemas-upnp-org:device:MediaRenderer:1 ; manufacturer=DENON PROFESSIONAL` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/denonavr/manifest.json>) |
| Marantz | Denon AVR Network Receivers | `deviceType=urn:schemas-upnp-org:device:MediaRenderer:1 ; manufacturer=Marantz` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/denonavr/manifest.json>) |
| Denon | Denon AVR Network Receivers | `deviceType=urn:schemas-upnp-org:device:MediaServer:1 ; manufacturer=Denon` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/denonavr/manifest.json>) |
| Denon | Denon AVR Network Receivers | `deviceType=urn:schemas-upnp-org:device:MediaServer:1 ; manufacturer=DENON` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/denonavr/manifest.json>) |
| Denon | Denon AVR Network Receivers | `deviceType=urn:schemas-upnp-org:device:MediaServer:1 ; manufacturer=DENON PROFESSIONAL` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/denonavr/manifest.json>) |
| Marantz | Denon AVR Network Receivers | `deviceType=urn:schemas-upnp-org:device:MediaServer:1 ; manufacturer=Marantz` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/denonavr/manifest.json>) |
| Denon | Denon AVR Network Receivers | `deviceType=urn:schemas-denon-com:device:AiosDevice:1 ; manufacturer=Denon` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/denonavr/manifest.json>) |
| Denon | Denon AVR Network Receivers | `deviceType=urn:schemas-denon-com:device:AiosDevice:1 ; manufacturer=DENON` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/denonavr/manifest.json>) |
| Denon | Denon AVR Network Receivers | `deviceType=urn:schemas-denon-com:device:AiosDevice:1 ; manufacturer=DENON PROFESSIONAL` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/denonavr/manifest.json>) |
| Marantz | Denon AVR Network Receivers | `deviceType=urn:schemas-denon-com:device:AiosDevice:1 ; manufacturer=Marantz` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/denonavr/manifest.json>) |
| DirecTV | DirecTV | `deviceType=urn:schemas-upnp-org:device:MediaServer:1 ; manufacturer=DIRECTV` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/directv/manifest.json>) |
| Generic | DLNA Digital Media Renderer | `deviceType=urn:schemas-upnp-org:device:MediaRenderer:1 ; st=urn:schemas-upnp-org:device:MediaRenderer:1` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/dlna_dmr/manifest.json>) |
| Generic | DLNA Digital Media Renderer | `deviceType=urn:schemas-upnp-org:device:MediaRenderer:2 ; st=urn:schemas-upnp-org:device:MediaRenderer:2` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/dlna_dmr/manifest.json>) |
| Generic | DLNA Digital Media Renderer | `deviceType=urn:schemas-upnp-org:device:MediaRenderer:3 ; st=urn:schemas-upnp-org:device:MediaRenderer:3` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/dlna_dmr/manifest.json>) |
| Generic | DLNA Digital Media Server | `deviceType=urn:schemas-upnp-org:device:MediaServer:1 ; st=urn:schemas-upnp-org:device:MediaServer:1` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/dlna_dms/manifest.json>) |
| Generic | DLNA Digital Media Server | `deviceType=urn:schemas-upnp-org:device:MediaServer:2 ; st=urn:schemas-upnp-org:device:MediaServer:2` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/dlna_dms/manifest.json>) |
| Generic | DLNA Digital Media Server | `deviceType=urn:schemas-upnp-org:device:MediaServer:3 ; st=urn:schemas-upnp-org:device:MediaServer:3` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/dlna_dms/manifest.json>) |
| Generic | DLNA Digital Media Server | `deviceType=urn:schemas-upnp-org:device:MediaServer:4 ; st=urn:schemas-upnp-org:device:MediaServer:4` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/dlna_dms/manifest.json>) |
| FRITZ! | FRITZ!Box Tools | `st=urn:schemas-upnp-org:device:fritzbox:1` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/fritz/manifest.json>) |
| Frontier Silicon | Frontier Silicon | `st=urn:schemas-frontier-silicon-com:undok:fsapi:1` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/frontier_silicon/manifest.json>) |
| Frontier Silicon | Frontier Silicon | `st=urn:schemas-frontier-silicon-com:invalid:fsapi:1` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/frontier_silicon/manifest.json>) |
| Harman | Harman Luxury Audio | `deviceType=urn:schemas-upnp-org:device:MediaRenderer:1 ; manufacturer=Harman Luxury Audio` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/harman_luxury/manifest.json>) |
| Harman | Harman Luxury Audio | `deviceType=urn:schemas-upnp-org:device:MediaRenderer:2 ; manufacturer=Harman Luxury Audio` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/harman_luxury/manifest.json>) |
| Logitech | Logitech Harmony Hub | `deviceType=urn:myharmony-com:device:harmony:1 ; manufacturer=Logitech` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/harmony/manifest.json>) |
| Hegel | Hegel Amplifier | `deviceType=urn:schemas-upnp-org:device:MediaRenderer:1 ; manufacturer=Hegel` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/hegel/manifest.json>) |
| Denon | Denon HEOS | `st=urn:schemas-denon-com:device:ACT-Denon:1` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/heos/manifest.json>) |
| Huawei | Huawei LTE | `deviceType=urn:schemas-upnp-org:device:InternetGatewayDevice:1 ; manufacturer=Huawei` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/huawei_lte/manifest.json>) |
| Huawei | Huawei LTE | `deviceType=urn:schemas-upnp-org:device:InternetGatewayDevice:1 ; manufacturer=Huawei Technologies Co., Ltd.` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/huawei_lte/manifest.json>) |
| SOYEA | Huawei LTE | `deviceType=urn:schemas-upnp-org:device:InternetGatewayDevice:1 ; manufacturer=SOYEA TECHNOLOGY CO., LTD.` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/huawei_lte/manifest.json>) |
| Hyperion | Hyperion | `manufacturer=Hyperion Open Source Ambient Lighting ; st=urn:hyperion-project.org:device:basic:1` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/hyperion/manifest.json>) |
| Imeon | Imeon Inverter | `deviceType=urn:schemas-upnp-org:device:Basic:1 ; manufacturer=IMEON ; st=upnp:rootdevice` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/imeon_inverter/manifest.json>) |
| Universal Devices | Universal Devices ISY/IoX | `deviceType=urn:udi-com:device:X_Insteon_Lighting_Device:1 ; manufacturer=Universal Devices Inc.` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/isy994/manifest.json>) |
| Kaleidescape | Kaleidescape | `deviceType=schemas-upnp-org:device:Basic:1 ; manufacturer=Kaleidescape, Inc.` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/kaleidescape/manifest.json>) |
| Keenetic | Keenetic NDMS2 Router | `deviceType=urn:schemas-upnp-org:device:InternetGatewayDevice:1 ; manufacturer=Keenetic Ltd.` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/keenetic_ndms2/manifest.json>) |
| Zyxel | Keenetic NDMS2 Router | `deviceType=urn:schemas-upnp-org:device:InternetGatewayDevice:1 ; manufacturer=ZyXEL Communications Corp.` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/keenetic_ndms2/manifest.json>) |
| LaMetric | LaMetric | `deviceType=urn:schemas-upnp-org:device:LaMetric:1` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/lametric/manifest.json>) |
| LibreWireless | LibreSync | `deviceType=urn:schemas-upnp-org:device:MediaRenderer:1 ; manufacturer=LibreWireless` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/libresync/manifest.json>) |
| LibreWireless | LibreSync | `deviceType=urn:schemas-upnp-org:device:MediaRenderer:1 ; modelDescription=LibreSyncDMR` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/libresync/manifest.json>) |
| Lyngdorf | Lyngdorf | `deviceType=urn:schemas-upnp-org:device:MediaRenderer:2 ; manufacturer=Lyngdorf` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/lyngdorf/manifest.json>) |
| Steinway Lyngdorf | Lyngdorf | `deviceType=urn:schemas-upnp-org:device:MediaRenderer:2 ; manufacturer=Steinway Lyngdorf` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/lyngdorf/manifest.json>) |
| Nanoleaf | Nanoleaf | `st=Nanoleaf_aurora:light` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/nanoleaf/manifest.json>) |
| Nanoleaf | Nanoleaf | `st=nanoleaf:nl29` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/nanoleaf/manifest.json>) |
| Nanoleaf | Nanoleaf | `st=nanoleaf:nl42` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/nanoleaf/manifest.json>) |
| Nanoleaf | Nanoleaf | `st=nanoleaf:nl52` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/nanoleaf/manifest.json>) |
| Nanoleaf | Nanoleaf | `st=nanoleaf:nl69` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/nanoleaf/manifest.json>) |
| Nanoleaf | Nanoleaf | `st=inanoleaf:nl81` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/nanoleaf/manifest.json>) |
| NETGEAR | NETGEAR | `deviceType=urn:schemas-upnp-org:device:InternetGatewayDevice:1 ; manufacturer=NETGEAR, Inc.` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/netgear/manifest.json>) |
| OctoPrint | OctoPrint | `deviceType=urn:schemas-upnp-org:device:Basic:1 ; manufacturer=The OctoPrint Project` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/octoprint/manifest.json>) |
| Onkyo | Onkyo | `deviceType=urn:schemas-upnp-org:device:MediaRenderer:1 ; manufacturer=ONKYO` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/onkyo/manifest.json>) |
| Onkyo | Onkyo | `deviceType=urn:schemas-upnp-org:device:MediaRenderer:2 ; manufacturer=ONKYO` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/onkyo/manifest.json>) |
| Onkyo | Onkyo | `deviceType=urn:schemas-upnp-org:device:MediaRenderer:3 ; manufacturer=ONKYO` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/onkyo/manifest.json>) |
| Onkyo | Onkyo | `deviceType=urn:schemas-upnp-org:device:MediaRenderer:1 ; manufacturer=Onkyo & Pioneer Corporation` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/onkyo/manifest.json>) |
| Onkyo | Onkyo | `deviceType=urn:schemas-upnp-org:device:MediaRenderer:2 ; manufacturer=Onkyo & Pioneer Corporation` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/onkyo/manifest.json>) |
| Onkyo | Onkyo | `deviceType=urn:schemas-upnp-org:device:MediaRenderer:3 ; manufacturer=Onkyo & Pioneer Corporation` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/onkyo/manifest.json>) |
| Pioneer | Onkyo | `deviceType=urn:schemas-upnp-org:device:MediaRenderer:1 ; manufacturer=Pioneer` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/onkyo/manifest.json>) |
| Pioneer | Onkyo | `deviceType=urn:schemas-upnp-org:device:MediaRenderer:2 ; manufacturer=Pioneer` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/onkyo/manifest.json>) |
| Pioneer | Onkyo | `deviceType=urn:schemas-upnp-org:device:MediaRenderer:3 ; manufacturer=Pioneer` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/onkyo/manifest.json>) |
| Linn | Linn / OpenHome | `st=urn:av-openhome-org:service:Product:1` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/openhome/manifest.json>) |
| Linn | Linn / OpenHome | `st=urn:av-openhome-org:service:Product:2` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/openhome/manifest.json>) |
| Linn | Linn / OpenHome | `st=urn:av-openhome-org:service:Product:3` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/openhome/manifest.json>) |
| Linn | Linn / OpenHome | `st=urn:av-openhome-org:service:Product:4` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/openhome/manifest.json>) |
| Roku | Roku | `deviceType=urn:roku-com:device:player:1-0 ; manufacturer=Roku ; st=roku:ecp` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/roku/manifest.json>) |
| Samsung | Samsung Smart TV | `st=urn:samsung.com:device:RemoteControlReceiver:1` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/samsungtv/manifest.json>) |
| Samsung | Samsung Smart TV | `st=urn:samsung.com:service:MainTVAgent2:1` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/samsungtv/manifest.json>) |
| Samsung | Samsung Smart TV | `manufacturer=Samsung ; st=urn:schemas-upnp-org:service:RenderingControl:1` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/samsungtv/manifest.json>) |
| Samsung | Samsung Smart TV | `manufacturer=Samsung Electronics ; st=urn:schemas-upnp-org:service:RenderingControl:1` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/samsungtv/manifest.json>) |
| Sonos | Sonos | `st=urn:schemas-upnp-org:device:ZonePlayer:1` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/sonos/manifest.json>) |
| Samsung | Samsung SyncThru Printer | `deviceType=urn:schemas-upnp-org:device:Printer:1 ; manufacturer=Samsung Electronics` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/syncthru/manifest.json>) |
| Synology | Synology DSM | `deviceType=urn:schemas-upnp-org:device:Basic:1 ; manufacturer=Synology` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/synology_dsm/manifest.json>) |
| Ubiquiti | UniFi Discovery | `manufacturer=Ubiquiti Networks ; modelDescription=UniFi Dream Machine` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/unifi_discovery/manifest.json>) |
| Ubiquiti | UniFi Discovery | `manufacturer=Ubiquiti Networks ; modelDescription=UniFi Dream Machine Pro` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/unifi_discovery/manifest.json>) |
| Ubiquiti | UniFi Discovery | `manufacturer=Ubiquiti Networks ; modelDescription=UniFi Dream Machine SE` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/unifi_discovery/manifest.json>) |
| Ubiquiti | UniFi Discovery | `manufacturer=Ubiquiti Networks ; modelDescription=UniFi Dream Machine Pro Max` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/unifi_discovery/manifest.json>) |
| Generic | UPnP/IGD | `st=urn:schemas-upnp-org:device:InternetGatewayDevice:1` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/upnp/manifest.json>) |
| Generic | UPnP/IGD | `st=urn:schemas-upnp-org:device:InternetGatewayDevice:2` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/upnp/manifest.json>) |
| Generic | UPnP/IGD | `nt=urn:schemas-upnp-org:device:InternetGatewayDevice:1` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/upnp/manifest.json>) |
| Generic | UPnP/IGD | `nt=urn:schemas-upnp-org:device:InternetGatewayDevice:2` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/upnp/manifest.json>) |
| Victron Energy | Victron GX | `X_MqttOnLan=1 ; manufacturer=Victron Energy` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/victron_gx/manifest.json>) |
| Victron Energy | Victron GX | `X_MqttTokenPairing=1 ; manufacturer=Victron Energy` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/victron_gx/manifest.json>) |
| LG | LG webOS TV | `st=urn:lge-com:service:webos-second-screen:1` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/webostv/manifest.json>) |
| Belkin | Belkin WeMo | `manufacturer=Belkin International Inc.` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/wemo/manifest.json>) |
| WiLight | WiLight | `manufacturer=All Automacao Ltda` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/wilight/manifest.json>) |
| Microsoft | Xbox | `manufacturer=Microsoft Corporation ; modelName=Xbox 360` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/xbox/manifest.json>) |
| Microsoft | Xbox | `manufacturer=Microsoft Corporation ; modelName=Xbox One` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/xbox/manifest.json>) |
| Yamaha | MusicCast | `manufacturer=Yamaha Corporation` | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/yamaha_musiccast/manifest.json>) |

## Matching guidance

- Parse header names case-insensitively. Some devices send unusual spacing, such as the Sonos `max-age = 1800`.
- Deduplicate by UDN and IP because `ssdp:all` produces multiple responses from one device.
- `MediaRenderer` and `MediaServer` are shared by TVs, receivers, speakers and NAS devices. Combine them with `manufacturer`.
- Normalize manufacturer case for matching and retain the raw value. Denon appears as `Denon`, `DENON` and `DENON PROFESSIONAL`.
- Fetch only `LOCATION` URLs that refer to the responding device or another expected local address. Parse XML with external entities disabled.

## Commands

```bash
nmap --script broadcast-upnp-info
nmap -sU -p 1900 --script upnp-info <ip>
tcpdump -n -s0 -A 'udp port 1900'
```

## Tools and specifications

- [UPnP Device Architecture 1.1](<https://upnp.org/specs/arch/UPnP-arch-DeviceArchitecture-v1.1.pdf>)
- [openHAB Denon/Marantz binding](<https://www.openhab.org/addons/bindings/denonmarantz>)
- [nmap/nmap](<https://github.com/nmap/nmap/tree/8a229adbab13afbcbc0ccdc3d67091392ae92031>) — broadcast-upnp-info.nse, upnp-info.nse and nselib/upnp.lua.
- [wireshark/wireshark](<https://github.com/wireshark/wireshark/tree/4819c69dff9f19833895046b439ac7758f1fcb61>) — SSDP is decoded in epan/dissectors/packet-http.c; capture with udp port 1900.
- [SoCo/SoCo](<https://github.com/SoCo/SoCo/tree/3a126d17ae57e1f92b918086dfeadb937c5fd5b3>) — Sonos UPnP library with a recorded discovery response.
- [ol-iver/denonavr](<https://github.com/ol-iver/denonavr/tree/a8209c44f036661b2ec3e908510464f7904263a2>) — Denon and Marantz SSDP discovery and description parsing.
- [home-assistant/core](<https://github.com/home-assistant/core/tree/fa6bf8a76258bf51b9fecfc80e38f748ad04685e>) — ssdp matching rules in integration manifests.
