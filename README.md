# ML Data Contract Validator

A practical portfolio project for data engineering, schema checks, and safe model inputs.

## Problem
Validate incoming tabular records for required fields, type, range, and missingness before inference.

## Run

Requires Python 3.10 or newer. This first version uses synthetic or hand-built examples and no private data.

```bash
python -m src.demo
```

## Engineering notes
- Inputs and outputs are explicit and easy to replace with a production data adapter.
- Baselines are intentionally transparent; no performance claim is made without a reproducible dataset and measurement protocol.
- For production, add authentication, observability, access controls, versioned data, and workload-specific evaluation.

## CV connection
This project is an independent portfolio implementation aligned with the skills and work areas documented in Ismail Ibrahim Haruna's CV. It does not contain employer code, confidential data, or employer results.

## License
MIT. See LICENSE.
