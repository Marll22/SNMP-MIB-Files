# Denon and Marantz

[Back to overview](../README.md)

## SSDP/UPnP and mDNS

Denon and Marantz receivers advertise UPnP `MediaRenderer` and `MediaServer` devices, as well as the vendor-specific `urn:schemas-denon-com:device:AiosDevice:1`. HEOS devices are also found by searching for `urn:schemas-denon-com:device:ACT-Denon:1`, which is the search target specified by the HEOS CLI specification. Newer HEOS products advertise mDNS `_heos-audio._tcp`.

```http
M-SEARCH * HTTP/1.1
HOST: 239.255.255.250:1900
MAN: "ssdp:discover"
MX: 2
ST: urn:schemas-denon-com:device:ACT-Denon:1
```

```bash
avahi-browse -rt _heos-audio._tcp
```

Abbreviated description of a Denon AVR-X1600H from the denonavr test data:

```xml
<root xmlns="urn:schemas-upnp-org:device-1-0" xmlns:DMH="http://www.dmglobal.com">
  <device>
    <deviceType>urn:schemas-denon-com:device:AiosDevice:1</deviceType>
    <friendlyName>Denon AVR-X1600H</friendlyName>
    <manufacturer>Denon</manufacturer>
    <modelName>Denon AVR-X1600H</modelName>
    <modelNumber>Aios 4.025</modelNumber>
    <serialNumber>XXX</serialNumber>
    <DMH:X_WebAPIPort>8080</DMH:X_WebAPIPort>
    <deviceList>
      <device>
        <deviceType>urn:schemas-upnp-org:device:MediaRenderer:1</deviceType>
        ...
      </device>
    </deviceList>
  </device>
</root>
```

In this example `modelNumber` is `Aios 4.025`, a platform version. Use `modelName` for the receiver model.

## Follow-up endpoints

| Endpoint or port | Use |
| --- | --- |
| http://<ip>:8080/description.xml | Fallback device description used by denonavr |
| http://<ip>:60006/upnp/desc/aios_device/aios_device.xml | Fallback description for 2016 and later receivers |
| /goform/Deviceinfo.xml | Additional device information |
| TCP 1255 / 1256 | HEOS CLI / secure HEOS CLI |
| TCP 23 | Telnet control for Denon/Marantz serial-over-IP commands |
| TCP 8080 | AVR Remote web API |

The [Denon exposed network interfaces manual](<https://manuals.denon.com/EUsecurity/EU/EN/index.php>) lists its SSDP entry as `UDP 1800`. Standard SSDP and the denonavr implementation use UDP 1900; use 1900 for discovery.

## Fingerprints

| Protocol | Product family | Type | Identifier | Notes | Source |
| --- | --- | --- | --- | --- | --- |
| SSDP | Denon AVR Network Receivers | ssdp_match | `deviceType=urn:schemas-upnp-org:device:MediaRenderer:1 ; manufacturer=Denon` | Home Assistant integration "denonavr"; all listed conditions must match. | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/denonavr/manifest.json>) |
| SSDP | Denon AVR Network Receivers | ssdp_match | `deviceType=urn:schemas-upnp-org:device:MediaRenderer:1 ; manufacturer=DENON` | Home Assistant integration "denonavr"; all listed conditions must match. | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/denonavr/manifest.json>) |
| SSDP | Denon AVR Network Receivers | ssdp_match | `deviceType=urn:schemas-upnp-org:device:MediaRenderer:1 ; manufacturer=DENON PROFESSIONAL` | Home Assistant integration "denonavr"; all listed conditions must match. | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/denonavr/manifest.json>) |
| SSDP | Denon AVR Network Receivers | ssdp_match | `deviceType=urn:schemas-upnp-org:device:MediaRenderer:1 ; manufacturer=Marantz` | Home Assistant integration "denonavr"; all listed conditions must match. | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/denonavr/manifest.json>) |
| SSDP | Denon AVR Network Receivers | ssdp_match | `deviceType=urn:schemas-upnp-org:device:MediaServer:1 ; manufacturer=Denon` | Home Assistant integration "denonavr"; all listed conditions must match. | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/denonavr/manifest.json>) |
| SSDP | Denon AVR Network Receivers | ssdp_match | `deviceType=urn:schemas-upnp-org:device:MediaServer:1 ; manufacturer=DENON` | Home Assistant integration "denonavr"; all listed conditions must match. | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/denonavr/manifest.json>) |
| SSDP | Denon AVR Network Receivers | ssdp_match | `deviceType=urn:schemas-upnp-org:device:MediaServer:1 ; manufacturer=DENON PROFESSIONAL` | Home Assistant integration "denonavr"; all listed conditions must match. | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/denonavr/manifest.json>) |
| SSDP | Denon AVR Network Receivers | ssdp_match | `deviceType=urn:schemas-upnp-org:device:MediaServer:1 ; manufacturer=Marantz` | Home Assistant integration "denonavr"; all listed conditions must match. | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/denonavr/manifest.json>) |
| SSDP | Denon AVR Network Receivers | ssdp_match | `deviceType=urn:schemas-denon-com:device:AiosDevice:1 ; manufacturer=Denon` | Home Assistant integration "denonavr"; all listed conditions must match. | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/denonavr/manifest.json>) |
| SSDP | Denon AVR Network Receivers | ssdp_match | `deviceType=urn:schemas-denon-com:device:AiosDevice:1 ; manufacturer=DENON` | Home Assistant integration "denonavr"; all listed conditions must match. | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/denonavr/manifest.json>) |
| SSDP | Denon AVR Network Receivers | ssdp_match | `deviceType=urn:schemas-denon-com:device:AiosDevice:1 ; manufacturer=DENON PROFESSIONAL` | Home Assistant integration "denonavr"; all listed conditions must match. | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/denonavr/manifest.json>) |
| SSDP | Denon AVR Network Receivers | ssdp_match | `deviceType=urn:schemas-denon-com:device:AiosDevice:1 ; manufacturer=Marantz` | Home Assistant integration "denonavr"; all listed conditions must match. | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/denonavr/manifest.json>) |
| mDNS | Denon HEOS | service_type | `_heos-audio._tcp` | Home Assistant integration "heos" matches this service type. | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/heos/manifest.json>) |
| SSDP | Denon HEOS | ssdp_match | `st=urn:schemas-denon-com:device:ACT-Denon:1` | Home Assistant integration "heos"; all listed conditions must match. | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/heos/manifest.json>) |
| SSDP | HEOS | ssdp_st | `urn:schemas-denon-com:device:ACT-Denon:1` | Vendor-documented HEOS discovery search target; HEOS CLI is TCP 1255. | [source](<https://www.marantz.com/on/demandware.static/-/Library-Sites-marantz_europe_shared/default/dw882a14f2/archive-downloads/heos_cli_protocol_specification_290616.pdf>) |
| SSDP | HEOS / AIOS AV receivers | xml_namespace | `http://www.dmglobal.com` | DMH namespace in Device description; examples include DMH:X_WebAPIPort. | [source](<https://github.com/ol-iver/denonavr/blob/a8209c44f036661b2ec3e908510464f7904263a2/tests/xml/AVR-X1600H_upnp.xml>) |
| SSDP | AV receivers | http_path | `http://<device>:8080/description.xml` | Fallback description URL. | [source](<https://github.com/ol-iver/denonavr/blob/a8209c44f036661b2ec3e908510464f7904263a2/denonavr/const.py>) |
| SSDP | AV receivers (2016 and later) | http_path | `http://<device>:60006/upnp/desc/aios_device/aios_device.xml` | Fallback description URL. | [source](<https://github.com/ol-iver/denonavr/blob/a8209c44f036661b2ec3e908510464f7904263a2/denonavr/const.py>) |
| SSDP | AV receivers | http_path | `/goform/Deviceinfo.xml` | Additional receiver information endpoint. | [source](<https://github.com/ol-iver/denonavr/blob/a8209c44f036661b2ec3e908510464f7904263a2/denonavr/const.py>) |

## CMDB mapping and existing SNMP data

Normalize `Denon`, `DENON` and `DENON PROFESSIONAL` to Denon, and keep Marantz as a separate manufacturer. Inspect embedded devices when the root device is an AIOS device. Use the UDN to merge multiple SSDP responses, then correlate with mDNS and MAC address.

Existing SNMP notes: [AV-DISCOVERY/Denon-RCS-ENCO-audio-followups.md](../../AV-DISCOVERY/Denon-RCS-ENCO-audio-followups.md).

## Tools and documentation

- [HEOS CLI protocol specification](<https://www.marantz.com/on/demandware.static/-/Library-Sites-marantz_europe_shared/default/dw882a14f2/archive-downloads/heos_cli_protocol_specification_290616.pdf>)
- [Home Assistant Denon AVR manifest](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/denonavr/manifest.json>)
- [Home Assistant HEOS manifest](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/heos/manifest.json>)
- [openHAB Denon/Marantz binding](<https://www.openhab.org/addons/bindings/denonmarantz>)
- [ol-iver/denonavr](<https://github.com/ol-iver/denonavr/tree/a8209c44f036661b2ec3e908510464f7904263a2>) — Python library for Denon and Marantz discovery and control.
