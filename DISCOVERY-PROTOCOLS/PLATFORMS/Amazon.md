# Amazon

## Fire TV

- Amazon documents that Fire TV devices support DIAL through the Whisperplay service. DIAL uses SSDP discovery.
- ADB network debugging uses a port in the range 5555 to 5585, commonly 5555, after debugging is enabled and the connection is allowed on the device.
- Fire Stick DHCP option 55: `1,3,6,15,26,28,51,58,59,43`.

## Blink

Home Assistant matches DHCP hostname `blink*` with MAC prefixes B8:5F:98, 00:03:7F or 20:A1:71. OUIs registered to Blink by Amazon: 3C:A0:70, 70:AD:43, 74:AB:93, F0:74:C1.

## Echo

No local Echo discovery fingerprint was confirmed in this pass. Amazon Technologies has many OUIs that are shared across Amazon products, so they were not added as Echo identifiers.

Sources: [Fire TV DIAL](https://developer.amazon.com/docs/fire-tv/dial-integration.html), [Fire TV ADB](https://developer.amazon.com/docs/fire-tv/connecting-adb-to-device.html), [Home Assistant Blink manifest](https://github.com/home-assistant/core/blob/6384c637bfa2230cf21ec3d17d49ab3e1d1d723e/homeassistant/components/blink/manifest.json).
