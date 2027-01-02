# Roku

Roku External Control Protocol (ECP).

1. Send an SSDP M-SEARCH to 239.255.255.250:1900 with `ST: roku:ecp`.
2. The response includes `ST: roku:ecp`, `Location: http://<ip>:8060/` and `USN: uuid:roku:ecp:<serial>`. The serial number follows `uuid:roku:ecp:`.
3. `GET http://<ip>:8060/query/device-info` returns XML with `udn`, `serial-number`, `device-id`, `vendor-name`, `model-number`, `model-name`, `wifi-mac`, `ethernet-mac`, `user-device-name`, `software-version` and `software-build`.

Roku Express 4K DHCP option 55 is `1,3,6,15,12`. Roku OUIs are listed in the CSV. Recog also matches Roku HTTP Server headers.

The existing CSV already has the SSDP match for `roku:ecp`.

Source: [Roku External Control API](https://developer.roku.com/docs/developer-program/discovery-and-launch/external-control-api.md).
