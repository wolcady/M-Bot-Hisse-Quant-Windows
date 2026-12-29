$ErrorActionPreference = "Stop"
$RepoRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $RepoRoot
$VenvPython = Join-Path $RepoRoot ".venv\Scripts\python.exe"
if (-not (Test-Path $VenvPython)) {
    & py -3.12 -m venv .venv
    if ($LASTEXITCODE -ne 0) { throw "Virtual environment creation failed." }
}
& $VenvPython -c "import sys; sys.exit(0 if sys.version_info[:2] == (3, 12) else 1)"
if ($LASTEXITCODE -ne 0) { throw "Expected Python 3.12 in .venv." }
& $VenvPython -m pip install --require-hashes -r requirements/runtime-win-py312.txt
if ($LASTEXITCODE -ne 0) { throw "Runtime dependency installation failed." }
& $VenvPython -m pip check
if ($LASTEXITCODE -ne 0) { throw "Dependency check failed." }
Write-Host "Runtime environment ready."
