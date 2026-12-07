# stockroom

Calculate replenishment quantities against minimum stock and target levels.

![Workflow](assets/flow.svg)

## Run

Python 3.9+; standard library only.

```bash
python3 main.py sample.csv
python3 main.py sample.csv --output report.json
python3 -m unittest discover -s tests -v
```

Required CSV columns: `sku,on_hand,reorder_at,target`.

```csv
sku,on_hand,reorder_at,target
PEN,4,5,20
```

The input is read-only. Invalid dates, values or required columns produce a clear error and non-zero exit status. Reports are JSON.

## Layout

- `main.py` — CLI and domain logic
- `tests/test_main.py` — regression test
- `sample.csv` — example input
- `assets/flow.svg` — workflow illustration

MIT licensed. Contributions with focused tests are welcome.
