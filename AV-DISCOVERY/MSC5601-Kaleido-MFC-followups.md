# Evertz 5601MSC SNMP defaults, Kaleido Software v14.2 community, and Ross MFC write-community default

SNMP identification notes for ServiceNow Discovery. Pull request #14 head `3c475f9b` was current before this commit. This commit does not change PR #14 files, Ross MIB or OID files, Evertz MIB files, or `OID/README.md`.

## Evertz 5601MSC

- PEN: 6827.
- The 5601MSC instruction manual page 102 says SNMP off is the default. SNMP status answers read requests and ignores write requests. SNMP on honors read and write requests.
- Default community strings are `public` for Com string Rd and `private` for Com string Wr. Strings are case-sensitive and can be a maximum of 16 characters.
- Page 103 says the unit can send traps to four destinations. Each destination has an enable control and an IP address.
- The stored `MSC5601-MIB` places the product under `1.3.6.1.4.1.6827.50.78`. That module does not define a serial-number object. Do not invent a serial OID.
- The manual says to contact Evertz customer service for the MIB. The stored module was already in the repository.
- Source: https://www.manualslib.com/manual/3327169/Evertz-5601msc.html?page=102
- Source: https://www.manualslib.com/manual/3327169/Evertz-5601msc.html?page=103
- Source: E/Evertz/MSC5601-MIB.mib

## Kaleido Software v14.2

- PEN: 3872.
- The Kaleido Software User's Manual v14.2, dated 2025-05-22, covers Kaleido-X, Kaleido-Modular, Kaleido-X16, Kaleido-MX, and Kaleido-Modular-X. The trap-target procedure says the Community box contains `public` by default.
- Source: https://manuals.plus/m/ca5b93429ae579f82c459ca94bcb38ea67192d425c13a521738b843fba7080d0

## Ross MFC write community

- PEN: 27399.
- Ross MFC release notes for MFC-8310-N, MFC-8320-N, MFC-8322-N, and MFC-OG3-N say the SNMP write community name is `private` by default. The current MFC-OG3-N guide still prints `public` and `private` as examples. The release note is the source that calls `private` a default.
- Pull request #14 already changes Ross MIB and OID files.
- Source: https://documentation.rossvideo.com/files/openGear%20Partners/MFC_Release_Notes_2.pdf
