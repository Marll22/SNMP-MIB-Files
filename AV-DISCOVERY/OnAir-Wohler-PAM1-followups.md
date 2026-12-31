# Studer OnAir 3000 SNMP files, Wohler AMP2-16V, and TSL PAM1 SNMP rechecks

SNMP identification notes for ServiceNow Discovery. Pull request #14 head `e28abec0` was current before this commit. This commit does not change PR #14 files, TSL MIB or OID files, or `OID/README.md`.

## Studer OnAir 3000 software version 6.0

- PEN: 26997.
- Operating instructions page 202 says the OnAir 3000 SNMP agent answers GET requests and sends traps. Managed objects include operating status, communication, power supplies, D21m, DSP card, audio clock, time sync, and disk space.
- The manual says a MIB describes the OnAir 3000 management data as a hierarchical namespace of OIDs. It does not print those numeric OIDs.
- Page 203 says traps are configured in `snmp.xml`, with a limit and an operator for each managed object. An `SNMP.ini` file must be present in the OA3000 folder of every subsystem. The trap manager IP address is defined in `SNMP.ini`. Desired traps are enabled in the `SNMP.xml` files.
- The fetched pages do not print a community string. Do not copy Solar Monitor `public` and `private` defaults onto an OnAir console. That Solar Monitor wiki is a different Studer product line.
- Source: https://www.manualslib.com/manual/1008654/Studer-Onair-3000.html?page=202
- Source: https://www.manualslib.com/manual/1008654/Studer-Onair-3000.html?page=203

## Wohler AMP2-16V

- The AMP2-16V series user guide revision M, May 8, 2017, extracted text does not mention SNMP. Ethernet is described for system software upgrades and LAN setup.
- Source: https://device.report/m/137c680b1128bb3a5ede4bd169c953b6ef404c74bd7e349cde51ef10ed65c040.pdf

## TSL PAM1

- PEN: 6853.
- The PAM1 MK2 user handbook issue 3 and the PAM1-3G8 handbook version 7 extracted text do not mention SNMP. Do not classify a PAM1 from the stored TSL alarm or MDU objects.
- Source: https://tslproducts.com/wp-content/uploads/Manuals/Audio/pam1-mk2-handbook-issue-3.pdf
- Source: https://tslproducts.com/wp-content/uploads/Manuals/Audio/pam1-3g8.pdf

## ServiceNow use

Classify an OnAir 3000 only after a walk shows the Studer tree. Do not invent OnAir OIDs from the prose MIB description. Do not expect AMP2-16V or PAM1 to answer SNMP from the manuals checked here.
