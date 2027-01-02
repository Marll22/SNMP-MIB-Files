# Belkin WeMo

pywemo searches SSDP with ST `urn:Belkin:service:basicevent:1`. The LOCATION header points to `/setup.xml`.

If the port is unknown, pywemo probes 49153, 49152, 49154, 49151 and 49155–49159 for `http://<host>:<port>/setup.xml`.

The description includes firmware version, MAC, model, model name and serial number.

The existing CSV already matches SSDP manufacturer `Belkin International Inc.`.

Source: [pywemo](https://github.com/pavoni/pywemo).
