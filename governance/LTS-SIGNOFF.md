# CDCABI 1.0 LTS signoff dossier — UNAPPROVED
All sections apply to the identical release commit and immutable artifact digests. This template is not a signature, license, registry authorization, or approval. Never commit registry credentials.
## A. ABI independent review
Reviewer (not implementation author): [pending]
Review commit and artifacts: [pending]
Evidence: 17 exported symbols, ABI contract snapshot, binary matrix, sanitizer/fuzzing, memory contract and error semantics; review compiler/arch loader and calling conventions; record finding IDs, severity, fixes and retests. No unresolved critical/high findings. Independent reviewer signs review and explicitly approves freeze.
## B. Physical runtime
Operator / independent verifier: [pending]
ESP32-S3 board, exact firmware, 10 boot UART logs, external calibrated meter CSV and energy uncertainty: [pending]
BitNet checkpoint and native executable digests, hardware/OS, generated output and eval timings: [pending]
No simulated or cross-build substitution. Browser CI is separate.
## C. Rights and registry
Owner: [pending] | chosen license for CDC spec: [pending] | original core/SDK: [pending]
CVNSS oracle: authorized external file only; redistribution permission: [pending]
TritCore: respect existing restrictions, not vendored. Model/dataset licenses: verify individually, no blanket grant.
npm @cdcabi/core; PyPI cdcabi; NuGet CDCABI.NET; ESP Component Registry proposed xulytiengviet/cdcabi; Cargo cdcabi: verify name control, trusted publishing identity and package-specific rights. Go module source only. Local archives are not public registry installs.
Record registry project URLs, maintainer identity, test/provenance artifacts, clean public install evidence after authorized publication.
## D. Maintainer decision
LTS support horizon (proposed 36 months), support matrix, contact, maintenance responsibility, incident and rollback procedure: [pending]
Independent signoff, rights approval and official LTS approval must be recorded by authorized humans separately. The author/assistant cannot approve its own implementation as independent audit. Score >=90 each track plus all mandatory gates, same commit. No stable release before all pass.

Technical artifacts are not evidence of reviewer identity or legal authority. Registry ownership must be confirmed by the authorized registry account holder and recorded with public project link after authorized publication. Until then, the project is a local-package candidate; no registry gates awarded.
