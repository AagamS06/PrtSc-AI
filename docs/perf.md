# PrtSc AI performance baselines (v1.1.0 + `--snip`)

Measured 2026-12-19 in a cloud Linux container (2 vCPU, Python 3.13, PyQt6, `QT_QPA_PLATFORM=offscreen`).
These are **not** representative of a real desktop; they only give a rough floor to compare later changes against.

| Metric | Value | Notes |
|---|---|---|
| `import main` (cold-ish, 3 runs) | 0.15-0.16 s | Python source, no PyInstaller. Biggest import costs: `requests` ~70 ms, `PyQt6.QtCore` ~16 ms (cumulative, `-X importtime`) |
| Idle RAM, app running offscreen | ~100 MB RSS | Tray + singleton server, no overlay/chat window open |

## Could not be measured here (needs a real desktop, do by hand)

- **Hotkey -> overlay latency** (needs a real display + global hotkey on Windows/Mac/Linux).
- **Cold start of the packaged build** (the PyInstaller `.exe` / `.app`, onefile unpack time).
- **RAM of the packaged build** with a real screen capture in memory.
- **Time-to-answer** (depends on provider, network and model; needs a real API key or a local Ollama).

Suggested manual method: Windows - `Measure-Command { .\PrtSc-AI.exe --version }` for cold start and Task Manager
"Working set" for RAM; stopwatch or screen recording from hotkey to overlay; time from clicking Send to the first
and last token.
