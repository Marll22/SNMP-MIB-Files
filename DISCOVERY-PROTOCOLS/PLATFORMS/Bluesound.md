# Bluesound

BluOS players advertise mDNS `_musc._tcp`, which is already in the CSV.

`GET http://<ip>:11000/SyncStatus` returns XML whose attributes include `modelName` (example `NODE 2`), `brand` (example `Bluesound`), `name`, `id` and `mac`. Discovery notes also mention port 11100.

Source: [BluShepherd API notes](https://raw.githubusercontent.com/superfell/BluShepherd/master/api.md). The BluOS manual PDF returned HTTP 403.
