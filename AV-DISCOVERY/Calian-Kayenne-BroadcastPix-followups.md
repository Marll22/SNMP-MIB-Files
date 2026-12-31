# Calian Decimator, Kayenne, Broadcast Pix, and remaining recorder and converter notes

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are recorded only when a checked source published them. Pull request #14 head `678774df` was current at the start of this pass. This branch does not change AJA, Ross, or Grass Valley MIB files already updated on pull request #14. PESA, NVISION, RFOptic, and the earlier intercom and optical notes were already on the remote branch in `66772dc9`.

## Calian SED Decimator D4

- PEN: 9633. IANA lists Calian, Ltd. The first registration address was SED Systems Canada. Do not confuse this spectrum monitor with Decimator Design AV converters.
- The Decimator D4 user manual says the SNMP interface is read-only and supports SNMPv2. The SNMP interface cannot perform measurements. MIBs download from the unit with the Download MIBs button, or from `http://192.168.10.10/schemas/ENTITY-MIB.mib`, `IADC-MIB.mib`, and `SEDSYSTEMS-MIB.mib`.
- Identification uses ENTITY-MIB. The manual prints hardware revision `1.3.6.1.2.1.47.1.1.1.1.8`, software revision `.1.10`, and serial number `.1.11`.
- The manual prints these IADC objects:
  - input overload `1.3.6.1.4.1.9633.4.1.1.0`
  - overall status `.4.1.2.0`
  - system up time `.4.1.3.0`
  - onboard temperature `.4.1.9.0`
  - center frequency `.4.1.10.0`
- The checked manual does not print a community default or a sysObjectID. GitHub code search for `IADC-MIB` and `SEDSYSTEMS-MIB` returned no file. The MIB files were not retrieved, so the printed OIDs are indexed as web-documented rows.
- Decimator Design MD-HX remains a USB-controlled AV converter. The earlier note already says the SED Systems Decimator is a different product.
- Source: https://www.calian.com/app/uploads/sites/8/2024/06/Decimator_D4_Users_Manual.pdf
- Source: https://www.iana.org/assignments/enterprise-numbers.txt

## Grass Valley Kayenne

- PEN: 4947.
- The Kayenne installation and service manual for software version 4.0 says SNMP is optional and requires a license key tied to the frame System ID. The switcher supports SNMP v1 and SNMP v2c.
- The manual names MIBs `gvg-reg`, `gvg-element`, `gvg-gcp`, and `gvg-vsm`, and says those files are available from Grass Valley Customer Support. Frame MIBs are `gvg-reg`, `gvg-element`, and `gvg-vsm`. Control-panel MIBs are `gvg-reg` and `gvg-gcp`.
- The frame monitoring table says system information includes serial number and software revision. The manual does not print the numeric OIDs for those fields. The existing Karrera row already records control-panel serial `gcpPanelSerialNumber` `1.3.6.1.4.1.4947.2.6.1.1.4`. Use that panel serial only after a walk confirms the Kayenne panel answers the same object. A Kayenne frame serial OID was not printed.
- SNMP is enabled on the frame and panel web pages. The operator configures trap destinations and a community name. The checked pages do not print a factory community default.
- Public copies of the Kayenne MIB files were not retrieved.
- Source: https://manualzz.com/doc/65926060/grass-valley-kayenne-installation-and-service-manual

## Broadcast Pix, Blackmagic Teranex, AJA Ki Pro Ultra, and Viz Trio

- Broadcast Pix: the BPswitch operators manual text checked in this pass does not contain the string SNMP. IANA 15353 is Integrated Digital Solutions Inc., not Broadcast Pix. No Broadcast Pix enterprise number was confirmed.
- Blackmagic Teranex: the Teranex developer notes describe a line-oriented text Ethernet protocol. Cerebrum lists a Teranex device protocol for control. The checked sources do not describe a Teranex SNMP agent. openGear SNMP remains a separate frame license.
- AJA Ki Pro Ultra: the Ki Pro Ultra 3.0r2 and 3.3r1 installation guides checked in this pass do not contain the string SNMP. The official AJA MIB zip v1.0.0 previously downloaded for this branch contained only FS modules. Do not reuse FS product roots for a Ki Pro.
- Viz Trio and Viz Pilot: the Viz Engine SNMP support page names two SNMP extension DLLs, one for Viz Engine and one for Viz Graphic Hub. The checked page does not name a Trio or Pilot SNMP agent.
- Source: https://support.broadcastpix.com/downloads/BPswitch%20Operators%20Manual.pdf
- Source: https://www.iana.org/assignments/enterprise-numbers.txt
- Source: https://www.easymanua.ls/blackmagicdesign/teranex-series/manual?p=343
- Source: https://manuals.plus/m/28331359ca677c7b5ed7f741ce7b6d41a9a20f90496c35d3ef8b8f95459fe61d.pdf
- Source: https://docs.vizrt.com/viz-engine-guide/5.4/SNMP_Support.html

## ServiceNow use

Classify a Calian Decimator from ENTITY-MIB serial and the printed `1.3.6.1.4.1.9633.4.1` status objects after a walk confirms that tree. Do not classify a Decimator Design converter from PEN 9633. Enable Kayenne SNMP only after the licensed option is installed, and do not invent a frame serial OID. Do not classify Broadcast Pix, Teranex, Ki Pro Ultra, Viz Trio, or Viz Pilot from an SNMP System OID row in this catalog.
