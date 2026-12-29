$ErrorActionPreference = "Stop"
$RepoRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $RepoRoot

$PreviousPythonPath = $env:PYTHONPATH
$SourcePath = Join-Path $RepoRoot "src"
if ([string]::IsNullOrWhiteSpace($PreviousPythonPath)) {
    $env:PYTHONPATH = $SourcePath
} else {
    $env:PYTHONPATH = "$SourcePath$([System.IO.Path]::PathSeparator)$PreviousPythonPath"
}

try {
    $VenvPython = Join-Path $RepoRoot ".venv\Scripts\python.exe"
    $PythonCommand = Get-Command py -ErrorAction SilentlyContinue
    if (Test-Path $VenvPython) {
        & $VenvPython -m mbot_hisse_quant.app
    } elseif ($PythonCommand) {
        & py -3.12 -m mbot_hisse_quant.app
    } else {
        $PythonCommand = Get-Command python -ErrorAction SilentlyContinue
        if (-not $PythonCommand) {
            throw "Python 3.12 was not found. Install Python 3.12 and reopen PowerShell."
        }
        & python -m mbot_hisse_quant.app
    }
    $ExitCode = $LASTEXITCODE
} finally {
    if ($null -eq $PreviousPythonPath) {
        Remove-Item Env:PYTHONPATH -ErrorAction SilentlyContinue
    } else {
        $env:PYTHONPATH = $PreviousPythonPath
    }
}

exit $ExitCode
