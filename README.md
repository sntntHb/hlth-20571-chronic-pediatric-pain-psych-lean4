# HLTH-20571: Lean 4 Elementary Ordered-Field Quantitative Model Inspired by HLTH-20571: Psychological Interventions for Chronic Pediatric Pain and Digital Family Access

[![Verify Lean 4](https://github.com/sntntHb/hlth-20571-chronic-pediatric-pain-psych-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20571-chronic-pediatric-pain-psych-lean4/actions/workflows/verify-lean4.yml) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25512850.svg)](https://doi.org/10.5281/zenodo.25512850)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) theoretical model formalization inspired by **HLTH-20571** (Christiane Hermann, *"Psychological interventions for chronic pediatric pain: state of the art, current developments and open questions"*, *Pain Management*, 2011, `doi:10.2217/pmt.11.48`).

## Verification
```bash
lean -o ChronicPediatricPainPsychResolution.olean ChronicPediatricPainPsychResolution.lean
python3 verify_all.py
```

## Citation & Permanent Archive
- **Zenodo Version DOI (`v1.0.0`):** [`10.5281/zenodo.25512850`](https://doi.org/10.5281/zenodo.25512850)
- **Zenodo Concept DOI (all versions):** [`10.5281/zenodo.25512849`](https://doi.org/10.5281/zenodo.25512849)

## Scope & Limitations (Archived)

This archived repository provides an elementary ordered-field quantitative formalization (partially template-based) inspired by the cited literature. The machine-checked proofs establish elementary algebraic and order-theoretic properties of the formal model and **do not resolve the underlying empirical, clinical, or public-health policy open problems** discussed in the referenced work.
