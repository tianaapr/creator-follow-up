# Windows test record

**Scope · Windows 11 virtual machine · 27 December 2026 · Windows PowerShell 5.1**

This is a personal device check with synthetic support cases. No tenant, cloud identity, administrator login or company asset was used. These observations describe a local lab before and after a Windows restart and are not an audit of a production network.

## Observed locally

| Signal | Outcome | What it tells the service desk |
|---|---|---|
| PowerShell and Windows build family | PowerShell 5.1, Windows 11 guest | The Windows commands ran in the intended guest. |
| Loopback name | Resolved locally | Local name resolution worked for localhost. |
| DNS Client service | Running | The service was running at sample time. |
| IPv4 support and interface availability | Both reported true | The stack and an interface were available. Reachability still requires a separate check. |
| Active IPv4 default route | One entry with destination 0.0.0.0/0 | PowerShell detected it in the active table. Two independent command-line checks also found a default entry. |
| Current-user Windows VPN profiles | Query completed with an empty list | No connection was attempted. Shared profiles and third-party VPN clients were outside the test. |

## Network retest

The first combined check stopped producing output before the default route result. I kept both network checks open until a normal Windows restart and separate queries returned results. A pending file is not evidence of a missing route or profile.

1. Run **[Check-Network.cmd](Check-Network.cmd)** in a disposable copy. It starts two independent read-only PowerShell queries. Wait until both output files have replaced their initial waiting messages. The window can close before the background route check finishes.
2. In **route-result.txt**, check the number of active IPv4 routes with a default destination. Cross-check with **[Observe-Route.cmd](Observe-Route.cmd)**. Both the active table from netsh and the output of route print matched in **route-observed.txt**. This exercise does not establish whether a remote application is reachable.
3. In **vpn-result.txt**, read the profile and connected counts. The [Windows VPN query](https://learn.microsoft.com/en-us/powershell/module/vpnclient/get-vpnconnection) returned zero for both in this lab. A missing result or an unavailable provider would leave the check open. A real access ticket would require an approved profile, a confirmed connection and a successful user task.
4. Keep the output files local. The checks do not record gateway addresses, VPN names or account identifiers.

## Reproduce in a disposable folder

Read the scripts first. For the original checks, keep both launchers, Review-Access.ps1 and requests.csv together. Both launchers create or replace their named text reports in that folder. Use a fresh copy. Raw local output stays out of version control.

1. **Check-Local.cmd** reads the synthetic ticket queue, counts each type of request, examines local interface configuration and checks localhost. It writes local-summary.txt and attempts the optional PowerShell routing exercise in local-access.txt.
2. **Check-Windows.cmd** checks the DNS Client service, IPv4, default route and Windows VPN profile query. It also attempts to resolve the public Microsoft Learn hostname. It does not open a VPN or log in. Its reports are device-check.txt and access-check.txt.
3. **Review-Access.ps1** returns proposed decisions for fictional requests. If local policy prevents scripts from running, leave the policy unchanged. The [Python version](rehearse.py) can run offline without Windows modules.

## Boundaries

A successful VPN profile query does not mean there is a working VPN. No network configuration was changed. [W01–W06](diagnostics.md) are training scenarios. The [account decisions](results.csv) are from the offline Python model. They do not represent real administrative activity.
