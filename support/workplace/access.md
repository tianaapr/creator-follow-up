# Access requests | Who needs what on Monday?

**Practice only.** All records are fictional. The AU-only location rule and the two job roles are choices for this lab. Decisions route work to an owner. They never change Microsoft 365, Microsoft Entra ID or Active Directory.

## A shift change at the venue

The new coordinator needs to read booking details and log exceptions. The analyst needs de-identified reporting data. Neither role should administer the directory or change the calendar integration. Check an approved task rather than copying the predecessor's access.

| Entitlement | Coordinator | Analyst | Leaver |
|---|---|---|---|
| Booking status and room | Read | None | None |
| Exception register | Add a case | Read masked cases | None |
| Aggregated reports | None | Read | None |
| Integration settings, payment processing and directory administration | None | None | None |

**Example M01.** Before the move, the coordinator can read a booking and create a case. After the move, the analyst should read totals and masked cases. Re-test both the new reporting permission and the loss of booking access. A successful report opening alone would miss retained access.

## Intake and routing

```mermaid
flowchart TD
  A["Confirm identity, authority and effective time"] --> B{"Valid and due now?"}
  B -->|No| C["Hold, clarify or schedule"]
  B -->|Yes| D{"Leaving?"}
  D -->|Yes| E["Contain access and protect records"]
  D -->|No| F{"Source of identity?"}
  F -->|AD| G["Refer to directory owner"]
  F -->|Cloud| H["Check approved role, location and seat"]
  H --> I["Plan starter or replace access"]
  E --> J["Check residual access and handover"]
  G --> J
  I --> J
```

## Service desk checklist

| When | First action | What the owner verifies before closure |
|---|---|---|
| Join | Confirm the request, matching identity, manager, start time and role. Stop on duplicates. | An authorised admin would check usage location, available licence and approved groups. The starter can sign in through the normal MFA process, read an allowed item and cannot change settings. |
| Move | Verify the existing identity and approved entitlement differences. Avoid granting the union of both roles. | The new task succeeds. A former task fails as expected. Record any approved temporary overlap and expiry separately. |
| Leave | Confirm the authorised departure time. At that time escalate access containment immediately, including active sessions and connected apps. | The identity owner checks sign-in and remaining app sessions. The records owner confirms retention, mailbox and file handover before licence removal or deletion is considered. No deletion is part of the lab. |
| Missing licence | Separate an unavailable seat from an existing licence with a disabled workload or a wider outage. | Check service health, licence assignment source and the affected workload. Refer procurement to the licence owner. Avoid duplicate accounts or an unapproved purchase. |
| Access denied | Capture time, the specific action, app, account source and whether peers are affected. Verify the person through an approved channel. | Check role, group and app-level permissions. Use an allowed task and a denied task to verify the outcome. Never request a password or MFA code. |

**Directory boundary.** In this exercise an AD-sourced identity goes to the on-premises directory owner for authoritative changes and synchronisation checks. Cloud-only identities go to the Entra owner. The Microsoft 365 admin reviews workload and licensing questions. A synced leaver needs coordinated containment across both owners. A disabled identity may still have an active application session.

**Priority rule.** Immediately route suspected unauthorised access or a missed departure cut-off to the security lead. Routine unapproved requests wait for the manager. The spreadsheet rehearsal does not handle emergencies.

## Notes to practise

**Starter update, J05**

> Your account request is approved. I’m checking licence availability with the service owner. I’ll update you by 11 am Sydney time. You won’t need to send me a password or a verification code.

**Internal handover, L01**

> HR has confirmed the departure time. The identity team owns sign-in and session checks. Records retention is still pending. Keep the mailbox and files intact and send the next agent the ticket reference, verification times and the records owner’s decision.

## Microsoft references

- [Microsoft 365 user and licence administration](https://learn.microsoft.com/en-us/microsoft-365/identity/add-users?view=o365-worldwide)
- [AD DS and Microsoft Entra ID](https://learn.microsoft.com/en-us/entra/fundamentals/compare)
- [Access revocation and session behaviour](https://learn.microsoft.com/en-us/entra/identity/users/users-revoke-access)
- [Departing employee workflow](https://learn.microsoft.com/en-us/microsoft-365/admin/add-users/remove-former-employee?view=o365-worldwide)
- [Service health](https://learn.microsoft.com/en-us/microsoft-365/enterprise/view-service-health?view=o365-worldwide)
