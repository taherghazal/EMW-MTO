# Applications Optimized Tunable Metamaterials for Adaptive Terahertz and Microwave Applications Using Quantum Machine Learning

This project is a research-oriented Python implementation built from the provided architecture, equations, algorithms, sample results, and the supplied experimental setup.

## Included components
- Architecture and source figures in `assets/`
- Reconstructed equations and algorithm notes in `docs/`
- Reproducible Python simulation in `src/main.py`
- Experimental setup metadata in `data/experimental_setup.json`
- Output CSV files and figures in `results/`
- Jupyter notebook starter in `notebooks/`

## Experimental setup
- Reconfigurable metamaterial type: Split-ring resonators (SRRs), Frequency-selective surfaces (FSS)
- Substrate material: Rogers RT/duroid 5880
- Relative permittivity: 2.2
- Fabrication techniques: Lithographic patterning, 3D printing, Chemical etching
- Etching depth: 50 µm
- Resolution: 10 µm
- Measurement chamber: Anechoic chamber, 3m × 3m × 3m
- Measurement device: Vector Network Analyzer, Keysight N5242A
- Frequency range: 10 MHz – 50 GHz
- Dynamic range: 140 dB
- Computing hardware: NVIDIA A100, Intel Xeon Gold 6226R, 128GB RAM
- Software: CST Microwave Studio, Python 3.9, TensorFlow 2.9

## Run
```bash
pip install -r requirements.txt
python src/main.py
```

## Disclaimer
The equations from the supplied screenshots were converted into computationally usable prototype forms for code implementation. Please validate every mathematical term against your manuscript source before submission.
