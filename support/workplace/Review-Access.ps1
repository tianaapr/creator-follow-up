# Fictional training queue. No directory, Graph or tenant operations.
$ErrorActionPreference = 'Stop'
function Get-LabDecision($r) {
    if ($r.Source -notin 'Cloud','AD' -or $r.Action -notin 'Join','Move','Leave' -or
        $r.Effective -notin 'Now','Later') { return 'Manual review' }
    if ($r.Approved -ne 'Yes') { return 'Hold approval' }
    if ($r.Action -ne 'Join' -and $r.Identity -ne 'Exists') { return 'Verify identity' }
    if ($r.Action -eq 'Join' -and $r.Identity -ne 'New') { return 'Check duplicate' }
    if ($r.Effective -eq 'Later') { return 'Schedule' }
    if ($r.Action -eq 'Leave') {
        if ($r.Source -eq 'AD') { return 'Contain with AD owner' }
        if ($r.Retention -ne 'Ready') { return 'Contain and retain' }
        return 'Contain and transfer'
    }
    if ($r.Role -notin 'Coordinator','Analyst') { return 'Escalate privilege' }
    if ($r.Source -eq 'AD') { return 'Route to AD owner' }
    if ($r.UsageLocation -ne 'AU') { return 'Confirm location' }
    if ($r.Seat -ne 'Yes') { return 'Request licence' }
    if ($r.Action -eq 'Move') { return 'Replace access' }
    return 'Plan starter'
}
$rows = @(Import-Csv -LiteralPath (Join-Path $PSScriptRoot 'requests.csv'))
if ($rows.Count -ne 20 -or @($rows.Ticket | Sort-Object -Unique).Count -ne 20) {
    throw 'Incomplete or duplicate training records'
}
foreach ($row in $rows) {
    $actual = Get-LabDecision $row
    if ($actual -ne $row.Expected) { throw ('Wrong route for ' + $row.Ticket) }
    [PSCustomObject]@{Ticket=$row.Ticket; Outcome=$actual; Result='PASS'}
}
