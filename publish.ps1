$ErrorActionPreference = 'Stop'
gh auth status
if ($LASTEXITCODE) { throw 'Run gh auth login first' }
$dir = Join-Path ([IO.Path]::GetTempPath()) ([guid]::NewGuid().ToString())
New-Item -ItemType Directory -Path $dir | Out-Null
foreach ($file in @('tracker.py','test_tracker.py','requirements.txt','run.ps1','README.md','LICENSE','.gitignore','publish.ps1')) {
    Copy-Item -LiteralPath (Join-Path $PSScriptRoot $file) -Destination $dir
}
Push-Location $dir
try {
    git init -b main
    if ($LASTEXITCODE) { throw 'git init failed' }
    git add -- .
    if ($LASTEXITCODE) { throw 'git add failed' }
    git -c user.name=ApplyLedger -c user.email=maintainer@example.invalid commit -m 'Initial public release'
    if ($LASTEXITCODE) { throw 'git commit failed' }
    gh repo create ApplyLedger --public --source . --remote origin --push
    if ($LASTEXITCODE) { throw 'See GitHub error above' }
} finally { Pop-Location }
