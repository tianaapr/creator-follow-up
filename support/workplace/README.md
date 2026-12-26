# Who should have access on Monday?

**Windows 11 · PowerShell · Microsoft 365 and directory support simulations**

A venue coordinator becomes a reporting analyst. Their new report opens, yet they can still create a booking exception. I would keep the ticket open until the old permission has been removed and a negative test confirms the change.

This is an AI-assisted personal exercise using fictional requests. It does not call Microsoft Graph, connect to a tenant, modify accounts, grant permissions or establish a VPN. AD and Entra decisions are rehearsed offline.

## Start here

| Time | Task | Evidence |
|---|---|---|
| 5 min | Check J01, M01 and L01 against the [access matrix](access.md). Explain why retention and access have different owners. | [20 fictional requests](requests.csv) |
| 10 min | Rehearse the change of role and test for old access. Try a blocked licence, a duplicate user and an unapproved move. | [Python simulation](rehearse.py) and [34 results](results.csv) |
| 10 min | Pick one of [six support tickets](diagnostics.md). Say what you would check first, what the observation proves and who receives the handover. | [Windows lab notes](windows.md) |
| 12 min | Open [practice.html](practice.html) from the extracted project and speak for 45 seconds before choosing an answer. | 12 timed English scenarios with explanations and a retry list |

## Reproduce the checks

From the repository root with Python 3.9+ and Node.js 18+ run the two local checks below. Python rewrites only this folder's results.csv. The first 20 rows test routing. The final 14 test effective permissions and safeguards on fictional sets. The Node test exercises 36 answer choices using a small DOM substitute. It does not measure browser layout.

```sh
python3 -B support/workplace/rehearse.py
node support/workplace/test-practice.cjs
```

For Windows, read [the scope and observed results](windows.md) before using the optional PowerShell check. For interview practice, download the project ZIP, extract it, then open **support/workplace/practice.html** in a browser. The page runs offline. Use the timer, give a response out loud and select an answer. Nothing is recorded. Reload to clear the session.

## Safari browser check · 27 December 2026

I opened the local HTML file in Safari on macOS and ran all 12 cases. This was a scripted set of choices to test the page. The score is a test fixture.

| Action | Observed result |
|---|---|
| Start the 45-second timer and leave the first case unanswered | The timer reached **Time up · retry**. The score and progress stayed at zero. Retry started at 45 seconds. |
| Select A for J05 and C for L01, then choose the correct answer for every other case | After each choice the answers locked. The score changed only for correct choices. |
| Select **See results** | Progress reached 12. The score was 10/12. The retry list contained only J05 and L01. |
| Select **Start again** | J05 returned with zero correct, empty progress and a fresh timer. |

The first case and the summary fitted a narrow Safari window. I also checked the first case in a wide desktop window. These checks used a resized Mac window, not a physical phone.

[Booking project and release decision](../../booking/README.md) · [Reporting incident and SLA exercise](../README.md)
