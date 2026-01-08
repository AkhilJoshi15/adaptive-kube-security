
# Adaptive Runtime Security for Kubernetes Using eBPF Telemetry and Machine Learning

This repository accompanies the research paper:

**Adaptive Runtime Security for Kubernetes Using eBPF Telemetry and Machine Learning**  
Akhil Joshi, Akshitha Segireddy

## Overview
This repository provides a **reference implementation** of the architecture and core logic described in the paper.  
It demonstrates how sidecarless eBPF telemetry, runtime risk scoring, and adaptive machine learning activation can be combined to achieve low-overhead Kubernetes runtime security.

This codebase is intended for **research inspection and reproducibility**, not for direct production deployment.

## System Design Summary
The system consists of five logical stages:

1. eBPF-based kernel telemetry (system calls, network flows, file access)
2. Userspace aggregation of lightweight signals
3. Runtime risk scoring using weighted multi-layer indicators
4. Adaptive activation of machine learning models when risk exceeds a threshold
5. Alert generation and external integration (SIEM, metrics)

A detailed architecture description is provided in `docs/architecture.md`.

## Repository Scope
- Demonstrates core algorithms and control flow
- Mirrors equations, thresholds, and logic from the paper
- Uses lightweight stubs instead of full kernel or ML implementations
- Does **not** include datasets or production deployment artifacts

## Code Structure
- `src/risk_scoring.py` – Implements runtime risk score aggregation (Equation 1 in the paper)
- `src/adaptive_activation.py` – Controls selective ML activation based on risk threshold
- `src/ebpf_telemetry_stub.py` – Placeholder for eBPF-derived telemetry
- `src/ml_models_stub.py` – Placeholder ML models (Isolation Forest, LSTM)
- `src/pipeline.py` – End-to-end data flow
- `tests/` – Minimal sanity tests for risk scoring logic

## Datasets
Evaluation in the paper uses:
- LID-DS (system calls)
- CICIDS2018 (network flows)
- Kubernetes audit logs (public + synthetic)

Datasets are **not redistributed** in this repository.

## Reproducibility Note
All thresholds, weights, and architectural decisions align with the experimental setup described in the paper.  
This repository is intentionally minimal to support transparency and peer review.

## License
MIT License
