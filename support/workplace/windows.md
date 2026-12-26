# Windows test record

**Scope · Windows 11 virtual machine · 27 December 2026 · Windows PowerShell 5.1**

This is a personal device check with synthetic support cases. No tenant, cloud identity, administrator login or company asset was used. These observations describe one guest session and are not an audit of a production network.

## Observed locally

| Signal | Outcome | What it tells the service desk |
|---|---|---|
| PowerShell and Windows build family | PowerShell 5.1, Windows 11 guest | The Windows commands ran in the intended guest. |
| Loopback name | Resolved locally | Local name resolution worked for localhost. |
| DNS Client service | Running | The service was running at sample time. |
| IPv4 support and interface availability | Both reported true | The stack and an interface were available. Reachability still requires a separate check. |

## Reproduce in a disposable folder

Read the scripts first. Keep the two launchers, Review-Access.ps1 and requests.csv together. Both launchers create or replace their named text reports in that folder. Use a fresh copy. Raw local output stays out of version control.

1. **Check-Local.cmd** reads the synthetic ticket queue, counts each type of request, examines local interface configuration and checks localhost. It writes local-summary.txt and attempts the optional PowerShell routing exercise in local-access.txt.
2. **Check-Windows.cmd** checks the DNS Client service, IPv4, default route and Windows VPN profile query. It also attempts to resolve the public Microsoft Learn hostname. It does not open a VPN or log in. Its reports are device-check.txt and access-check.txt.
3. **Review-Access.ps1** returns proposed decisions for fictional requests. If local policy prevents scripts from running, leave the policy unchanged. The [Python version](rehearse.py) can run offline without Windows modules.

## Boundaries

A successful VPN profile query does not mean there is a working VPN. No network configuration was changed. [W01–W06](diagnostics.md) are training scenarios. The [account decisions](results.csv) are from the offline Python model. They do not represent real administrative activity.
