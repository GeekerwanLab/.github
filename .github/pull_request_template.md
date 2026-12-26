## Summary
<!-- Briefly explain what problem this PR solves or what capability it adds -->

- Related Issue: Fixes GeekerwanLab/GLaDiOS#
- Related Cross-Repo PR (if any): GeekerwanLab/<repo>#

## Change Type
- [ ] `feat` New feature / adaptation
- [ ] `fix` Bug fix
- [ ] `perf` Performance / memory optimization
- [ ] `build/deps` Build pipeline or `deps.lock.json` bump
- [ ] `legal/docs` License / attribution / documentation update

## Verification (Report honestly; mark untested items explicitly)
- [ ] Host core tests: `swift test -c release`
- [ ] Deployment & script tests: `python3 -B -m unittest discover -s Tests/Deployment -p 'test_*.py'`
- [ ] Lockfile & notice sync check: `python3 -B scripts/sync.py --verify`
- [ ] Simulator UI verification (if UI changed)
- [ ] On-device build / install / real game run (state device, OS version, game, and key metrics)

## License & Privacy Compliance Checklist (Required)
- [ ] No signing certificates, `.mobileprovision`, `.p12`, `.ipa`, device UDIDs, game files, or local `/Users/` paths committed
- [ ] No Apple proprietary libraries (`libmetalirconverter.dylib`) or Microsoft VC++ Redist committed
- [ ] All upstream copyright headers, `BCD Material` lines, and license texts preserved; new original files include `Copyright (c) 2026 GeekerwanLab` and SPDX identifier
- [ ] If dependencies changed, `deps.lock.json`, `legal/LICENSES/`, and auto-generated `THIRD-PARTY-NOTICES.md` are updated
- [ ] If modifying an MIT/Apache fork, no GPL code was introduced into it
