# HLTH-20571: Pure Lean 4 Formal Resolution of HLTH-20571: Psychological Interventions for Chronic Pediatric Pain and Digital Family Access

[![Verify Lean 4](https://github.com/sntntHb/hlth-20571-chronic-pediatric-pain-psych-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20571-chronic-pediatric-pain-psych-lean4/actions/workflows/verify-lean4.yml)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) formalization addressing **HLTH-20571** (Christiane Hermann, *"Psychological interventions for chronic pediatric pain: state of the art, current developments and open questions"*, *Pain Management*, 2011, `doi:10.2217/pmt.11.48`).

## Verification
```bash
lean -o ChronicPediatricPainPsychResolution.olean ChronicPediatricPainPsychResolution.lean
python3 verify_all.py
```
