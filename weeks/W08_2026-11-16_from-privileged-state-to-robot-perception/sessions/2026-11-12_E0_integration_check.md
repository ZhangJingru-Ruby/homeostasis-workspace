# E0: Narrow Integration Verification

**Date:** 2026-11-12  
**Status:** BLOCKED — kinder packages not installed in homeostasis venv  
**Reference:** W08 plan.md E0; W07 E0-A/E0-B baseline evidence

## E0.1 Dependency Repos HEAD and Working Tree Status ✅

All three dependency repos are at expected commits with clean working trees:

| Repo | Path | HEAD | Status |
|------|------|------|--------|
| kindergarden | `../kindergarden` | `3f57bb6e` (2026-10-21) | clean |
| kinder-baselines | `../kinder-baselines` | `0c13d8bb` (2026-10-21) | clean |
| homeostasis | `.` | `445ab10` (2026-11-11) | clean |

**Verification:**
```bash
# kindergarden
cd ../kindergarden && git log -1 --format="%H %ci %s"
# 3f57bb6e07f89f8701e6b86410c773860ea9db2d 2026-10-21 01:51:07 -0400 Fix limb contact dynamics and resting poses (#217)

# kinder-baselines
cd ../kinder-baselines && git log -1 --format="%H %ci %s"
# 0c13d8bb70d7edbb605db166dbfc82d1c2a432fd 2026-10-21 17:38:49 -0400 kinder-pddlstream-planning: ... (#182)

# homeostasis
git log -1 --format="%H %ci %s"
# 445ab1020e46bf567ff506a028f255ece5bcccd6 2026-11-11 17:19:33 +0800 feat(F2-F3): init homeostasis repo skeleton
```

All repos match STATE.md declared versions. No uncommitted changes.

## E0.2 Homeostasis Venv Installed Packages ❌ INCOMPLETE

**Python environment:**
- Python 3.11.15
- venv location: `/Users/rubyzhang/AREA/HOMEOSTASIS/code/homeostasis/.venv`

**Installed packages (kinder-related only):**
```
bilevel_planning==0.1.4  ✅ (from PyPI, matches pin)
kindergarden             ❌ NOT INSTALLED
kinder                   ❌ NOT INSTALLED (kindergarden registers as 'kinder' in imports)
kinder_bilevel_planning  ❌ NOT INSTALLED
kinder_models            ❌ NOT INSTALLED
```

**Module import check:**
```python
import homeostasis  # ✅ works, resolves to src/homeostasis/__init__.py
import bilevel_planning  # ✅ works, version check passes
import kinder  # ❌ ImportError: No module named 'kinder'
```

**F3 smoke tests:** 4/4 PASS (test_smoke.py), but these only verify:
1. homeostasis editable source path
2. core types instantiation
3. bilevel_planning==0.1.4 version

The smoke tests do NOT import kinder or attempt environment construction.

## E0.3 KinematicShelf3D-o1-v0 Environment Registration ⏸️ BLOCKED

Cannot verify without kindergarden package installed. W07 E0-B confirmed this environment exists and runs successfully with:
- Env ID: `kinder/KinematicShelf3D-o1-v0`
- Registration: `kinder.register_all_environments()` then `kinder.make(env_id)`
- W07 E0-B result: outcome A (success), planning 41.6s, execution 1.2s, 210 steps

**Deferred until kinder packages installed.**

## E0.4 TAMP Observation/State Conversion Contract ⏸️ BLOCKED

Cannot inspect without kinder_bilevel_planning and kinder_models installed.

**Known from W07 E0-A static audit:**
- Planning input: `ObjectCentricState` (hashable object→features dict)
- Obtained by: `observation_space.devectorize(obs)` in `env_models/*/observation_to_state`
- KinematicShelf3D predicates: `OnFixture`, `OnGround`, `Holding`, `HandEmpty`
- No camera→state path exists in W07 baseline

**Contract fields to verify after install:**
- Required robot state fields (base pose, joint angles, gripper)
- Object fields (id, pose, fixture assignment)
- Fixture/surface fields
- Goal representation

**Deferred until packages installed.**

## E0.5 Dependency Setup Verification ❌ MISMATCH

**Declared dependencies (pyproject.toml):**
```toml
dependencies = [
    "bilevel_planning==0.1.4",
]
```

**Actual requirements:**
- ✅ bilevel_planning 0.1.4 installed (PyPI)
- ❌ kindergarden (../kindergarden) — not declared, not installed
- ❌ kinder_bilevel_planning (../kinder-baselines/kinder-bilevel-planning) — not declared, not installed
- ❌ kinder_models (../kinder-baselines/kinder-models) — not declared, not installed

**Missing installation manifest:**
- No `requirements.txt` or install script in homeostasis repo
- No editable install declarations for local kinder dependencies
- pyproject.toml only declares bilevel_planning from PyPI

**kinder-baselines dependency chain (from W07 E0-A):**
- kinder-bilevel-planning depends on: kindergarden>=0.2.4, bilevel_planning>=0.1.4, kinder_models (via prpl_requirements.txt)
- kinder-models depends on: kindergarden, various PRPL packages

**Consequence:** Current homeostasis venv cannot run any kinder environment or TAMP baseline. This blocks E0.3, E0.4, and all of E1–E5.

## E0 Summary

| Check | Status | Blocker |
|-------|--------|---------|
| E0.1 Dependency repo HEADs | ✅ PASS | — |
| E0.2 Installed package versions | ⚠️ INCOMPLETE | kinder packages missing |
| E0.3 Environment registration | ⏸️ BLOCKED | needs E0.2 |
| E0.4 TAMP contract inspection | ⏸️ BLOCKED | needs E0.2 |
| E0.5 Dependency setup validation | ❌ MISMATCH | install manifest missing |

**Overall E0 result:** BLOCKED by missing kinder package installation.

**W07 baseline reuse:** W07 E0-B receipt (seed 0, outcome A, 41.6s planning, 210 steps) remains valid as the reference TAMP execution. Do not rerun full planning until integration is complete.

## Next Steps

1. **Install kinder dependencies** into homeostasis venv:
   - `cd ../kindergarden && pip install -e .`
   - `cd ../kinder-baselines/kinder-models && pip install -e .`
   - `cd ../kinder-baselines/kinder-bilevel-planning && pip install -e .`
   - Verify imports and module `__file__` paths

2. **Complete E0.3:** One seeded environment reset to confirm registration
3. **Complete E0.4:** Inspect TAMP input contract from actual env_models code
4. **Proceed to E1:** Camera frame capture

**Installation requires explicit approval** per engineering architecture ownership rules (do not modify dependencies without authorization).
