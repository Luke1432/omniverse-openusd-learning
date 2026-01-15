# OpenUSD (NVIDIA Omniverse stack) – Hello USD

This mini project uses NVIDIA's OpenUSD (via conda-forge `openusd`) to generate a USD scene with Python and preview it in `usdview` (Storm renderer).

## Run
1) Generate the scene:
micromamba run -n openusd python main.py

2) View the result (X11 mode for rendering):
QT_QPA_PLATFORM=xcb XDG_SESSION_TYPE=x11 micromamba run -n openusd usdview scene.usda

## What it demonstrates
- Creating a USD Stage and prim hierarchy (/World)
- Authoring multiple Sphere prims
- Applying transforms (translate op) via the USD Python API
=======
# omniverse-openusd-learning
A repository for all my tests and learning process for the NVIDIA Omniverse. 
