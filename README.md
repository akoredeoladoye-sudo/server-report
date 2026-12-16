# Server Report
Reads `servers.json` to report total, running, and stopped servers, servers missing an `owner` tag, and servers at or above 80% CPU, saving flagged servers to `report.csv`.
## Run
```bash
python3 inventory.py
