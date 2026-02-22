import argparse
import yaml
import numpy as np
import os
import pandas as pd
import time
import json
import logging

def load_data(input_path):
    if not os.path.exists(input_path):
        raise FileNotFoundError("Input file not found")

    df = pd.read_csv(input_path)

    if df.empty:
        raise ValueError("Input CSV is empty")

    if "close" not in df.columns:
        raise ValueError("Missing 'close' column")

    return df
def process_data(df, window):
    df["rolling_mean"] = df["close"].rolling(window=window).mean()
    df["signal"] = (df["close"] > df["rolling_mean"]).astype(int)
    return df
def compute_metrics(df, version, seed, start_time):
    rows_processed = len(df)
    signal_rate = df["signal"].mean()
    latency_ms = int((time.time() - start_time) * 1000)

    metrics = {
        "version": version,
        "rows_processed": rows_processed,
        "metric": "signal_rate",
        "value": round(signal_rate, 4),
        "latency_ms": latency_ms,
        "seed": seed,
        "status": "success"
    }

    return metrics
def save_metrics(metrics, output_path):
    with open(output_path, "w") as f:
        json.dump(metrics, f, indent=4)

    print(json.dumps(metrics, indent=4))

def main():
    start_time= time.time()
    parser = argparse.ArgumentParser()

    parser.add_argument("--input", required=True)
    parser.add_argument("--config", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--log-file", required=True)

    args = parser.parse_args()
    logging.basicConfig(
    filename=args.log_file,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)    
    try:
       logging.info("Job started")
       print("Input file:", args.input)
       print("Config file:", args.config)
       print("Output file:", args.output)
       print("Log file:", args.log_file)

 

       with open(args.config, "r") as f:
           config = yaml.safe_load(f)

       seed = config["seed"]
       window = config["window"]
       version = config["version"]

       np.random.seed(seed)
       logging.info(f"Config loaded: seed={seed}, window={window}, version={version}")
       df = load_data(args.input)
       logging.info(f"Data loaded: {len(df)} rows")
        
       
       logging.info("Rolling mean calculated and signalsgenerated")
       df = process_data(df, window)
       metrics = compute_metrics(df, version, seed, start_time)
       logging.info(f"Metrics: signal_rate={metrics['value']}, rows_processed={metrics['rows_processed']}")
       save_metrics(metrics, args.output)
       logging.info("Job completed successfully")

    except Exception as e:
        logging.error(str(e))

        error_output = {
            "version": config["version"] if 'config' in locals() else "unknown",
            "status": "error",
            "error_message": str(e)
        }
        with open(args.output, "w") as f:
            json.dump(error_output, f, indent=4)

        print(json.dumps(error_output, indent=4))

        exit(1)
    


    

if __name__ == "__main__":
    main()