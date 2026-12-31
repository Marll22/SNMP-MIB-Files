# Hitachi CP-X SNMP setup, Christie LW502 MIB download, NEC PA803U network supplement, Optoma W501, and BenQ SH910 SNMP server field

SNMP identification notes for ServiceNow Discovery. Pull request #14 head `c950b9d0` was current before this commit. This commit does not change PR #14 files, Hitachi MIB files, Christie MIB files, NEC OID files, or `OID/README.md`.

## Hitachi CP-X10000 and CP-X3021WN

- PEN: 116.
- The CP-X10000 series network guide says SNMP is enabled on Port Settings, a trap address is set, and the community name is configured under Security Settings. The community name can be up to 64 alphanumeric characters. A network restart is required after the community name changes. The fetched guide does not print a factory community name.
- The CP-X3021WN and CP-X2521WN manual page 58 says Port Settings includes Download MIB file. SNMP port enable, trap address, community name, and failure or warning traps are configured in the web UI. A network restart is required after port or community changes. The fetched page does not print a factory community name.
- Source: https://www.manualzz.com/doc/11698995/hitachi-cp-x10000-series-network-guide
- Source: https://manualsdump.com/en/manuals/hitachi-cp-x3021wn-cp-x2521wn/112282/174

## Christie LW502, LWU502, and LX602

- PEN: 25766.
- The LW502/LWU502/LX602 network guide says Port Settings can download a MIB file, enable the SNMP port, and set a trap address. Security Settings configure an SNMP community name of up to 64 alphanumeric characters. A network restart is required after those changes. The fetched guide does not print a factory community name.
- Source: https://www.christiedigital.com/globalassets/resources/public/020-001071-02-christie-lit-guid-set-ap-series-net.pdf

## NEC NP-PA803U network documents

- PEN: 119.
- The NP-PA803U user's manual English v2 and the network settings supplement for PA, PX, and PH, firmware 1.10 or later, were fetched in this pass. Neither fetched text mentions SNMP. The supplement says wired LAN is disabled by default on some models and that a network password screen appears on first wired-LAN setup.
- A Nagios forum post uses community `public` as a check_snmp example. That example is not a factory-default statement from the fetched NEC documents.
- Source: https://sharp-displays.jp.sharp/support/webdl/dl_service/data/manual/en/pa803u/PA803U_manual_ENG_v2.pdf
- Source: https://sharp-displays.jp.sharp/support/webdl/dl_service/data/projector/manual/PJ_network_settings_supplement_for_PA_PX_PH.pdf

## Optoma W501 and BenQ SH910

- The Optoma W501 manual fetched in this pass lists Crestron, Extron, PJLink, AMX, Telnet, and HTTP control. The fetched manual text does not mention SNMP. The web admin default password printed in that manual is `admin`.
- The BenQ SH910 user manual Mail page shows an SNMP Server field with four blank address fields. The fetched manual text does not print an SNMP community string. The BenQ network operation guide fetched in this pass does not mention SNMP.
- Source: https://www.optoma.co.uk/uploads/manuals/W501-M-en-GB.pdf
- Source: https://www.bhphotovideo.com/lit_files/47029.pdf
- Source: http://benqimage.blob.core.windows.net/driver-us-file/NetworkOperationGuide.pdf

## ServiceNow use

Enable Hitachi and Christie LW502 SNMP in the projector web UI and set the community before Discovery. Download the MIB from the projector when the manual says the MIB file is available there. Do not assume community `public` on Hitachi CP-X, Christie LW502, NEC PA803U, Optoma W501, or BenQ SH910 from the sources checked here.
