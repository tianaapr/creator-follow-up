# Windows first response | One device or the whole venue?

**Fictional tickets.** Start with when the problem began, who is affected, whether work can continue and what changed. Confirm the last successful action. Use a synthetic reference in screenshots and keep raw device and tenant information out of public notes.

## Decide what the symptoms support

| Ticket | Symptom | Next check and handover | Recovery evidence |
|---|---|---|---|
| W01 · Windows app | A booking opens on the web but the Windows client freezes on one device | Save unsent work. Record the app version and failure time. Check Task Manager and the matching Application log entry. Restart only the affected app after saving. Escalate repeats to desktop support. | Reopen the same test booking twice without a hang. Compare with the web view. |
| W02 · IP | An adapter has a 169.254.x.x address, no IPv4 gateway and no venue access | Verify the intended adapter and link. Compare another authorised device on the same network. Check DHCP status with the network team. Avoid guessing a static address. | Expected lease and default route on the intended adapter, then a successful test booking. |
| W03 · DNS | A known public name resolves but a venue name fails only off-site | Confirm the approved VPN state and which resolver should answer the private name. Compare one working device. Escalate internal DNS or route differences to network support. | The expected private name resolves and the app opens over the approved path. |
| W04 · VPN | A remote user has internet access but a saved VPN profile is disconnected | Check whether the organisation uses the Windows client or a separate client. Verify profile, device time, sign-in prompt and error code. Keep certificate checks and MFA in place. | A supported connection shows connected, the internal name resolves and an authorised task succeeds. |
| W05 · Microsoft 365 | Several users lose one workload at the same time | Check scope across devices and channels. An authorised admin checks the relevant service incident before anyone resets a profile. | Incident recovery confirmed and two affected users can complete a saved test action. |
| W06 · Permission | Only the new analyst can sign in but cannot open a report | Verify role change, report access, group assignment and licensing with the app owner. Compare required permissions with the role matrix. | New report access succeeds. The old booking task remains unavailable. |

### Reading local checks

Run the included Windows check in a disposable copy. For a manual walkthrough use these read-only PowerShell commands locally. Their output may include device details. Record only the conclusion in a shared ticket.

```powershell
Get-Service -Name Dnscache
Get-NetIPConfiguration
Get-NetRoute -AddressFamily IPv4 -DestinationPrefix '0.0.0.0/0'
Resolve-DnsName -Name learn.microsoft.com
Get-VpnConnection
Get-WinEvent -FilterHashtable @{ LogName='Application'; Level=2; StartTime=(Get-Date).AddHours(-1) } -MaxEvents 5
```

A local loopback result checks the local stack. It cannot establish public connectivity. A default route alone cannot prove that traffic reaches an application. Windows VPN profile enumeration says nothing about third-party clients or an actual tunnel. The manual event-log step should only be used for the affected app at the relevant time. The automatic check does not export logs, device identifiers, account names or addresses.

### Example W03 handover

> At 09:10 Sydney time one off-site coordinator could open the public help page but could not resolve the venue name. A colleague on site could open the booking page. We have not established the cause. Network support will check the expected private resolver and route. Please use the agreed phone escalation for urgent bookings. Next update at 09:30.

## Technical references

[IP configuration](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ipconfig) · [DNS troubleshooting](https://learn.microsoft.com/en-us/windows-server/networking/dns/troubleshoot/troubleshoot-dns-client) · [Get-NetRoute](https://learn.microsoft.com/en-us/powershell/module/nettcpip/get-netroute) · [Get-VpnConnection](https://learn.microsoft.com/en-us/powershell/module/vpnclient/get-vpnconnection)
