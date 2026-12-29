# UIX native Windows browser acceptance

Pull main and restart run.ps1. Open http://127.0.0.1:8765/.

1. Live home shows no synthetic financial values.
2. Service state changes from loading to API: ok | Veri: not_connected | Analiz: not_implemented.
3. V0.33 Demo opens archived prototype with explicit demo label; return link works.
4. Health and API status links return JSON.
5. Stop server while live page remains open; within 15 seconds state reports unknown. Restart server; within 15 seconds state recovers.
6. Browser developer console has no unexpected module or JavaScript errors during normal operation. Network errors during deliberate shutdown are expected.

Record user observations and CI result before closure. HTTP smoke tests alone do not execute browser JavaScript. No financial data provider is connected.
