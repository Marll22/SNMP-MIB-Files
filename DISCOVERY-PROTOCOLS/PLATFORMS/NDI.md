# NDI

NDI is NewTek's IP video protocol. IANA registers the service name `ndi` for "IP based video discovery and usage". The IANA entry does not state the DNS-SD transport suffix, so the CSV records `_ndi` rather than `_ndi._tcp`.

| Port | Use |
| --- | --- |
| UDP 5353 | mDNS announcement of current NDI sources |
| TCP 5959 | Optional NDI Discovery Server |
| TCP 5960 | Query a host for the NDI sources running on it |
| TCP 5961 and up | NDI streams |

Source: [NDI related network ports](https://raw.githubusercontent.com/NDI-BSantos/NDI-Docs/master/white-paper/ndi-related-network-ports.md).
