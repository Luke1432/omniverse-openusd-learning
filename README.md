# Omniverse + OpenUSD Learning

This repository contains small, hands-on experiments using **OpenUSD** (the core scene description technology used by NVIDIA Omniverse) on Linux.

## Requirements
- NVIDIA GPU + driver working (`nvidia-smi`)
- OpenUSD tools available via micromamba:
  - Environment name: `openusd`

## Quick start

Generate a simple scene:
```bash
micromamba run -n openusd python main.py

