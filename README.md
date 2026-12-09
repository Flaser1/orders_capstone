# Orders Capstone

The application processes a list of orders stored in code (`RAW_ORDERS` in `app.py`). It validates and normalizes every record, rejects invalid and duplicate ones, turns valid records into `Order` objects, selects paid orders from the countries set in the configuration, and prints a summary as a single JSON document to standard output.

## Requirements

- Python 3.12 (version pinned in `.python-version`)
- [uv](https://docs.astral.sh/uv/)
- Docker (only for running in a container)

## Project structure

```
.
├── app.py              # the whole application: validation, transformation, summary, main()
├── tests/              # pytest tests (conftest.py, test_app.py)
├── results/            # saved results: Ruff, pytest + coverage, JSON outputs, error runs
├── pyproject.toml      # dependencies and tool configuration
├── uv.lock             # locked dependency versions
├── .python-version
├── .env.example        # configuration template
├── Dockerfile
├── .dockerignore
└── .gitignore
```

## Configuration

Copy the template and adjust the values if needed:

```bash
cp .env.example .env
```

`.env` is private and is not committed to the repository or copied into the Docker image.

All variables are required. A missing or empty value stops the program with a configuration error (exit code 2).

| Variable | Description | Example |
|---|---|---|
| `ALLOWED_COUNTRIES` | Country codes accepted in the data, comma-separated. `UNKNOWN` stands for orders without a country. | `PL,DE,FR,ES,UNKNOWN` |
| `REPORT_COUNTRIES` | Countries included in the summary. Each one must be listed in `ALLOWED_COUNTRIES`. | `PL,DE,UNKNOWN` |
| `HIGH_VALUE_THRESHOLD_GROSZE` | High-value order threshold in grosze, a positive integer (`10000` = 100.00 PLN). | `10000` |
| `LOG_LEVEL` | Log level: `DEBUG`, `INFO`, `WARNING`, `ERROR` or `CRITICAL`. | `WARNING` |

Formatting rules:

- country lists must not contain empty elements (`PL,,DE` and `PL,` are invalid); letter case and spaces around codes do not matter,
- no quotes and no trailing comments on value lines. Docker reads an `--env-file` literally, so quotes would become part of the value,
- variables already set in the environment take precedence over values from `.env`.

## Installing dependencies

```bash
uv sync --locked
```

## Tests and code quality

Tests with line and branch coverage (required minimum: 90%):

```bash
uv run --locked pytest --cov=app --cov-branch --cov-report=term-missing --cov-fail-under=90
```

Lint:

```bash
uv run --locked ruff check .
```

## Running locally

```bash
uv run --locked python app.py
```

Save only the JSON output to a file (logs stay in the terminal):

```bash
uv run --locked python app.py > results/local.json
```

## Running in Docker

Build the image:

```bash
docker build --target runtime -t orders-capstone .
```

Run with the configuration from `.env`:

```bash
docker run --rm --network none --env-file .env orders-capstone
```

- `--env-file` passes the variables to the process in the container; the `.env` file is not copied into the image.
- `--network none`: the data is in the code, so the application needs no network at runtime. Network access is only needed while building the image (to download dependencies).
- The image contains no default settings. Started without configuration, it exits with code 2.
- The process runs as the unprivileged user `10001:10001` and does not write any files.
- Do not use `-t` when saving the output to a file: terminal mode merges stdout and stderr into one stream.

A single variable can be overridden with `-e`, for example:

```bash
docker run --rm --network none --env-file .env -e REPORT_COUNTRIES=PL orders-capstone
```

## Output

- **stdout**: the summary as one JSON document,
- **stderr**: logs (not part of the JSON document).

All amounts are in grosze (integers). Main summary fields:

| Field | Meaning |
|---|---|
| `input_count`, `valid_count`, `rejected_count` | number of input, valid and rejected records |
| `selected_paid_count`, `excluded_valid_count` | valid paid orders from report countries / remaining valid orders |
| `selected_paid_units`, `selected_paid_revenue_grosze` | units and revenue of the selected orders |
| `valid_order_ids`, `selected_order_ids`, `high_value_order_ids` | sorted order numbers |
| `paid_by_country`, `paid_by_product`, `paid_orders_by_tag` | summaries of the selected orders by country, product and tag |
| `rejected` | rejected records: record number, raw data, reason code and detail |

## Exit codes

| Code | Meaning |
|---|---|
| `0` | success, JSON printed to stdout |
| `2` | configuration error (missing or invalid variable); stdout is empty |
| `3` | processing error; stdout is empty |

## Processing rules (summary)

- `order_id` and `customer_id`: an integer or a string of ASCII digits, range 1–1,000,000,000; booleans are rejected,
- status: `paid`, `pending` or `cancelled` (case and surrounding spaces are ignored),
- the SKU must exist in the product catalog; quantity 1–1000,
- price as text with a `.` or `,` separator, non-negative, up to 1,000,000 PLN, precise to one grosz (`1.001` is rejected),
- records with the same `order_id` after normalization (e.g. `1001` and `"001001"`) are all rejected, including the first occurrence.

## Comparing local and container output

```bash
uv run --locked python app.py > results/local.json
docker run --rm --network none --env-file .env orders-capstone > results/docker.json
uv run python -c "import json; a = json.load(open('results/local.json')); b = json.load(open('results/docker.json')); print(a == b)"
```

Expected result: `True`.
