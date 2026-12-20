# De-identification of Clinical Notes under Distribution Shift

Code for the paper "De-identification of Clinical Notes under Distribution Shift".

## Release status

Status: Released (v0.9.0). The tagger, the synthetic shift benchmarks and the
HIPAA surrogate generator are public; the paper itself is still under review.

## Quick start

```bash
pip install -r requirements.txt
python src/deid.py --config configs/shift_benchmark.yaml
```
