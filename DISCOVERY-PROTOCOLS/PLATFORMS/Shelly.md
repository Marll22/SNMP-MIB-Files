# Shelly

Gen2 and later Shelly devices advertise `_http._tcp` and `_shelly._tcp`. The TXT record includes `gen=2` or `gen=3`, which distinguishes them from Gen1 when discovery uses `_http._tcp`.

`GET http://<ip>/shelly` is equivalent to `Shelly.GetDeviceInfo`. Example Gen2 fields: `mac` `F008D1D8B8B8`, `model` `SPSW-004PE16EU`, `gen` 2, `fw_id`, `ver`, `app`.

Sources: [Shelly mDNS](https://shelly-api-docs.shelly.cloud/gen2/General/mDNS), [Shelly device info](https://shelly-api-docs.shelly.cloud/gen2/ComponentsAndServices/Shelly/).
