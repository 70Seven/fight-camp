# 222-M8 Chromium verification — 2026-12-16 JST

## Reproducible candidate
- Main base commit: e4fca219bdfb9df82dc77b86490a76516ff17779
- Main release commit: e47d20247041e49fa2d2a383b8df8d7d619515fe
- Preserved file: mma-career-v222-M8.html on this branch
- Exact size: 7,869,870 bytes
- SHA-256: 7855b170c413a6e398eaaa775e5a969ac5fbda7ae66c48fbf164a647c883fb43
- Git blob: 22db1694283098dbd89360437c5e6fc58c7cb1f0

## Verified in actual Chromium
- GitHub Actions run 49577514754: build from immutable M7, verify hashes, actual browser smoke on 390×844 and 320×568, preserve HTML in transfer branch; success.
- Independent local Chromium on downloaded artifact 16897812511: same SHA-256 and Git blob. Both viewport sizes register eight attributes, reopen a save snapshot, open sparring, click jab and verify opponent HP and player's ST decrease. Diagnostics show M8 actually executes. Screenshots visually inspected. JS exceptions: 0.
- Legacy V222-created save restored in M8. Name, week=2, eight attributes, funds=300000, weight class agree.
- Official bout: actually clicked three rest weeks, handled sponsor choice event, selected contract and completed eligible weigh-in (eligible weight set as a fixture), chose striking plan, entry, auto and 4x speed. R1 KO/TKO victory; wins=1, history length=1, week=5. 13 observed bout state changes; M8 diagnostics recorded 71 frames, 8 adjustments.
- Deterministic failed weigh-in scenario with synthetic excess weight and forced failing RNG: no bout or record; week 4→5; 20000 game-currency penalty.
- Injury fixture: fatigue 0/100 risk 1%/50%; severe injury prevents training. Weekly treatment with intentionally failed early RNG draws resolves on week four (0%, 15%, 40%, 100%); training available again.
- Zero JS exceptions in the four additional scenarios. No test data or common private-key/token patterns found in the exact game HTML.
- Limitations: origin-less localStorage shim (not persistence on actual Safari), simulated fixtures for eligible/failed weigh-in and severe injury, no iPhone hardware, no exhaustive animation or all-save-schema coverage.

## Large-file workflow that actually worked
Direct 7.9 MB UTF-8 and 10.5 MB base64 API blob uploads failed with an HTTP/2 body error. Instead:
1. Put only the small verified transformation script and browser test into a separate transfer branch.
2. GitHub Actions checks out the immutable base commit and reconstructs the exact candidate, checking the expected SHA-256 and Git blob. Pin a compatible runner for Playwright (ubuntu-24.04, not ubuntu-latest for 1.51).
3. Upload the candidate as an Actions artifact; connector download_workflow_artifact returns a file in the working container. Unzip and independently hash it before testing. Artifact 16897812511 was successfully retrieved this way even when the initial browser installation failed.
4. On successful Chromium test, commit the exact candidate to the transfer branch with ordinary non-force git push. A subsequent main release can use the existing blob SHA with create_tree/create_commit/update_ref and expected main head, without transferring the HTML again.
5. Never treat CI reconstruction as V242 original recovery. Original V242 still missing, no hash or bytes, no delta parts transferred. Keep the original recovery instructions unchanged.
6. Public Pages deployment workflow run 49578798947 succeeded. Exact public response verification is a separate step in verify-m8.yml.

## Final public verification
Exact public response verification succeeded on 2026-12-16 00:41 JST. Run 49578976715, job 152664788363 fetched https://70seven.github.io/fight-camp/?v=222-M8 and matched the candidate SHA-256. First request timed out; retry returned exact bytes. Both GitHub Pages deployment (49578798947) and independent public response check passed.
