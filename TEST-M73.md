# M73 regression supplement — 2026-12-18 JST

Tested HTML at ce13480c495a3cf8abd63b4540b8f024311b6d0b.
Published main commit 89f15469efee3368e3d95d4c4c2c9f96b629dbf8.
Pages verification run 50287470427 succeeded; SHA-256, size and Git blob exactly match.

Additional Chromium 390×844 test after the development record was committed:
- New registration → CONTROL sparring → stop simulation clock, set enemy intent to sweep, fix RNG at 0.01 only for the real enemy action dispatcher.
- Actual reversal from player top to enemy top; M73 paired bridge starts 1, frames 10, completed 1, interrupted 0.
- Maximum normalized joint displacement per frame during this bridge: raw candidate 21.8550, displayed 4.6111. This is same-trial before/after interpolation, not a comparison to M72.
- Exit through actual sparring exit button; original career JSON exactly restored. No page errors.
- Total M73 browser runs: player sweep at 390×844 and 320×568; normal 4x AUTO; enemy sweep at 390×844. All four restored career state. Storage is in-memory substitute, not native localStorage. Enemy reversal conditions are controlled; not an uncontrolled AI encounter.
- Remaining: interruption by actual next attack, real-device/native save, official bouts, weigh-in, injury, generation succession, full body occlusion.
