# Windows setup and manual verification

## Requirements

- Windows 10 or Windows 11.
- Python 3.12 available as the Windows Python Launcher command `py -3.12`.
- PowerShell.

No WSL2, broker account, market-data credentials, or paid service is required.

## Prepare the isolated runtime

Run `./setup.ps1` from the repository root. It creates `.venv` using Python 3.12, installs the hash-locked runtime requirements and runs `pip check`. The runtime lock is currently empty because the service uses only the standard library. Future runtime dependencies must be pinned with transitive hashes and validated on Windows. The launcher prefers `.venv` when present; the existing system Python fallback is retained during foundation migration. Development tools are separate and are not installed by setup.

## Start the service

From the repository root in PowerShell:

```powershell
./run.ps1
```

The service should report that it is listening on `http://127.0.0.1:8765`. Keep this terminal open and open `http://127.0.0.1:8765/` in a browser. The accepted V0.33 prototype should appear with a status line showing API health, market-data state, and analysis state.

## Verify in a second PowerShell window

```powershell
Invoke-RestMethod http://127.0.0.1:8765/
Invoke-RestMethod http://127.0.0.1:8765/health
Invoke-RestMethod http://127.0.0.1:8765/api/v1/status
```

Expected behavior:

- Root serves the V0.33 UI host; `/api` returns service discovery links.
- Health returns `status: ok`, `market_data: not_connected`, and `analysis: not_implemented`.
- Versioned status reports analysis and recommendations as not implemented and broker orders/options as out of scope.
- Unknown paths return HTTP 404.
- Invalid host, port, or log level configuration prevents startup with a clear error.
- Stop the service with Ctrl+C.

To test a non-default local port for one session:

```powershell
$env:MBOT_PORT = "8877"
./run.ps1
Remove-Item Env:MBOT_PORT
```

To test invalid configuration, set `MBOT_PORT` to a non-number or an out-of-range value. The service should refuse to start rather than silently selecting another port.

## Current limits

This is a minimal backend shell. It serves the V0.33 demo UI but does not save data, connect to a market provider, run analysis, create recommendations, or schedule the 15-minute market refresh. Those features belong to later phases.
