# Google Nest

- Google Cast devices advertise `_googlecast._tcp`, already recorded with TXT keys `fn`, `md`, `ca` and `id`.
- `GET http://<ip>:8008/setup/eureka_info?params=device_info,name` returns device information, including manufacturer, and the name. The Cast control channel is TCP 8009.
- Recog Chromecast TLS subject: CN with a short identifier and a 12-character identifier, OU Cast or Google TV, O=Google Inc.
- Chromecast DHCP option 55: `1,33,3,6,15,28,51,58,59`.
- Home Assistant Nest discovery matches MAC prefixes 18:B4:30, 64:16:66 and D8:EB:46.
- Nest Hub Gen 2 DHCP option 55: `1,3,6`, with OUI 1C:53:F9.

No separate Weave discovery fingerprint was confirmed.

Source: [pychromecast dial.py](https://github.com/home-assistant-libs/pychromecast/blob/dc7a1ade3aea4a996bde98621fa07720e94ba789/pychromecast/dial.py).
