# Run on a disposable Windows CI runner with the Microsoft Power Query SDK.
# The temporary connector packages the staged file as a resource. All M transformations are unchanged.
param([Parameter(Mandatory)][string] $PQTest)
$ErrorActionPreference = 'Stop'
$model = Get-Content -Raw "$PSScriptRoot/CreatorOps.SemanticModel/model.bim" | ConvertFrom-Json
$source = $model.model.tables[0].partitions[0].source.expression -join "`n"
$lab = Join-Path $env:RUNNER_TEMP 'CreatorQuery'
New-Item -ItemType Directory -Path $lab | Out-Null
$feed = 'C:\Users\Public\Documents\CreatorOpsLab\visits.csv'
$inputCall = 'File.Contents("' + $feed + '")'
if (-not $source.Contains($inputCall)) { throw 'Unexpected PBIP data source' }
$source = $source.Replace($inputCall, 'Extension.Contents("visits.csv")')
@"
section CreatorLab;
[DataSource.Kind="CreatorLab"]
shared CreatorLab.Contents = () as table =>
$source;
CreatorLab = [
    TestConnection = (dataSourcePath) => { "CreatorLab.Contents" },
    Authentication = [Anonymous = []],
    Label = "Fictional visit extract"
];
"@ | Set-Content "$lab/CreatorLab.pq" -Encoding utf8
foreach ($day in 10,11,10) {
    & "$PSScriptRoot/Day$day.cmd"
    if ($LASTEXITCODE) { throw 'Cannot stage the sample' }
    Copy-Item $feed "$lab/visits.csv" -Force
    Compress-Archive -Path "$lab/CreatorLab.pq","$lab/visits.csv" -DestinationPath "$lab/CreatorLab.zip"
    Move-Item "$lab/CreatorLab.zip" "$lab/CreatorLab.mez" -Force
    $query = "$lab/Check.query.pq"
    $extension = "$lab/CreatorLab.mez"
    'CreatorLab.Contents()' | Set-Content $query -Encoding utf8
    & $PQTest credential-template -e $extension -q $query -ak Anonymous | & $PQTest set-credential -e $extension -q $query
    if ($LASTEXITCODE) { throw 'Anonymous test source setup failed' }
    $due = if ($day -eq 10) { 11 } else { 12 }
    $complete = if ($day -eq 10) { 14 } else { 15 }
    @"
let
    Rows = CreatorLab.Contents(),
    Valid = Table.RowCount(Rows) = 36 and List.Distinct(Rows[As of]) = {"2026-12-$day"}
        and List.Count(List.Select(Rows[SQL result], each _ = "Follow up")) = $due
        and List.Count(List.Select(Rows[SQL result], each _ = "Complete")) = $complete
        and List.Count(List.Select(Rows[SQL result], each _ = "Review")) = 4
in
    if Valid then #table({"Evidence"}, {{"VERIFIED_DAY_${day}_ROWS_36"}}) else error "Unexpected daily result"
"@ | Set-Content $query -Encoding utf8
    $result = & $PQTest run-test -e $extension -q $query -p
    if ($LASTEXITCODE -or ($result -join ' ') -notmatch "VERIFIED_DAY_${day}_ROWS_36") {
        $result | Select-Object -First 60
        throw "Check failed for day $day"
    }
    Write-Host "PASS Power Query day $day 36 rows, $due due, $complete complete"
}
