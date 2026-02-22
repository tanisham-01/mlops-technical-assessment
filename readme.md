MLOps Engineering Technical Assessment
Overview

This project implements a miniature MLOps-style batch pipeline that:

Loads configuration from a YAML file

Processes cryptocurrency OHLCV data

Computes a rolling mean on the close column

Generates trading signals

Outputs structured metrics in JSON format

Logs execution details

Runs inside a Docker container

The pipeline is deterministic and reproducible using a fixed random seed.

Project Structure
mlops-assessment/
│
├── run.py
├── config.yaml
├── data.csv
├── requirements.txt
├── Dockerfile
├── metrics.json
├── run.log
└── README.md
Configuration File (config.yaml)
seed: 42
window: 5
version: "v1"

seed → ensures reproducibility

window → rolling mean window size

version → pipeline version identifier

Pipeline Logic

The pipeline performs the following steps:

Load configuration

Set random seed for deterministic execution

Validate and load input CSV

Compute rolling mean on the close column

Generate signals:

1 if close > rolling_mean

0 otherwise

Compute metrics:

rows_processed

signal_rate

latency_ms

Write results to metrics.json

Log execution details to run.log

Local Execution
Install Dependencies
pip install -r requirements.txt
Run Locally
python run.py --input data.csv --config config.yaml --output metrics.json --log-file run.log
Docker Execution (Mandatory)
Build Docker Image
docker build -t mlops-task .
Run Container
docker run --rm mlops-task

The container:

Executes the pipeline automatically

Generates metrics.json

Generates run.log

Prints final metrics to stdout

Exits with status code 0 on success

Expected Output (metrics.json)

Example structure:

{
    "version": "v1",
    "rows_processed": 10000,
    "metric": "signal_rate",
    "value": 0.4990,
    "latency_ms": 127,
    "seed": 42,
    "status": "success"
}

If an error occurs:

{
    "version": "v1",
    "status": "error",
    "error_message": "Description of error"
}
Logging

All execution steps are recorded in run.log, including:

Job start

Configuration verification

Data ingestion

Processing steps

Metrics summary

Job completion

Error reporting (if applicable)

Dependencies

pandas

numpy

pyyaml

Reproducibility

Deterministic execution via fixed random seed

Configuration-driven behavior

No hardcoded paths or parameters

Identical outputs across repeated runs