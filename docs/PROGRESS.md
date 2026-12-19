# Progress log

Running log for the daily PrtSc AI v2.0.0 work. Newest entry last.

## 2026-12-19 (Sat)
**State found:** `main` is at v1.1.0 (last commit 2026-11-14). There were no earlier daily branches or PRs and no
`docs/` folder, so none of the roadmap items for 23 Nov - 17 Dec had been started. The 17 Dec launch date has passed.

**Done (23 Nov MUST items):**
- `--snip` CLI flag: sends a snip request to the running copy over the existing QLocalServer singleton and exits
  (0 = triggered, 1 = PrtSc AI not running). Works with older running copies too (they treat any non-`hello:` message as a snip).
- `tests/test_snip_flag.py` covers both the not-running and running cases against a real QLocalServer (offscreen).
- `docs/perf.md` with the baselines that can be measured in the cloud, and a list of what must be measured by hand.

**Tests:** `test_providers.py`, `test_mac.py`, `test_snip_flag.py` pass offscreen on Linux. A manual run of the app offscreen
followed by `main.py --snip` returned 0; without a running copy it returned 1. Not verified on real Windows/Mac/Linux desktops.

**Blocked / decision for Aagam:** The remaining roadmap (platform interface, streaming, Linux backends, offline mode, AppImage)
is roughly three weeks of work and the launch window has passed. Per the run rules I did not start large features after 17 Dec.
Decide whether to (a) re-plan v2.0.0 with new dates and let the daily run continue from 24 Nov's item, or (b) ship what exists.

**Next:** 24 Nov item (platform interface behind winsys/macsys, linux stub) if (a).
