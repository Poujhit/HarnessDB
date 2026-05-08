#!/bin/bash

set -e

: '
OpenClaw 

:
  ./run_full_eval.sh
  ./run_full_eval.sh --with-claw-import
  ./run_full_eval.sh --skip-import
  ./run_full_eval.sh --sample 0
  ./run_full_eval.sh --sample 1 --with-claw-import
  ./run_full_eval.sh --force-ingest
'

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
INPUT_FILE="$SCRIPT_DIR/../data/locomo10.json"
RESULT_DIR="$SCRIPT_DIR/result"
OUTPUT_CSV="$RESULT_DIR/qa_results.csv"
GATEWAY_TOKEN="90f2d2dc2f7b4d50cb943d3d3345e667bb3e9bcb7ec3a1fb"


SKIP_IMPORT=false
WITH_CLAW_IMPORT=false
FORCE_INGEST=false
SAMPLE_IDX=""

while [[ $# -gt 0 ]]; do
    case $1 in
        --skip-import)
            SKIP_IMPORT=true
            shift
            ;;
        --with-claw-import)
            WITH_CLAW_IMPORT=true
            shift
            ;;
        --force-ingest)
            FORCE_INGEST=true
            shift
            ;;
        --sample)
            if [ -z "$2" ] || [[ "$2" == --* ]]; then
                echo ":
                exit 1
            fi
            SAMPLE_IDX="$2"
            shift 2
            ;;
        *)
            echo ":  $1"
            shift
            ;;
    esac
done

SAMPLE_ARG=""
if [ -n "$SAMPLE_IDX" ]; then
    SAMPLE_ARG="--sample $SAMPLE_IDX"
    OUTPUT_CSV="$RESULT_DIR/qa_results_sample${SAMPLE_IDX}.csv"
fi

FORCE_INGEST_ARG=""
if [ "$FORCE_INGEST" = true ]; then
    FORCE_INGEST_ARG="--force-ingest"
fi

mkdir -p "$RESULT_DIR"

if [ "$SKIP_IMPORT" = false ]; then
    if [ "$WITH_CLAW_IMPORT" = true ]; then
        echo "[1/5]  OpenViking  OpenClaw..."

        python "$SCRIPT_DIR/import_to_ov.py" --no-user-agent-id --input "$INPUT_FILE" $FORCE_INGEST_ARG $SAMPLE_ARG > "$RESULT_DIR/import_ov.log" 2>&1 &
        PID_OV=$!

        python "$SCRIPT_DIR/eval.py" ingest "$INPUT_FILE" $FORCE_INGEST_ARG --token "$GATEWAY_TOKEN" $SAMPLE_ARG > "$RESULT_DIR/import_claw.log" 2>&1 &
        PID_CLAW=$!

        wait $PID_OV $PID_CLAW
    else
        echo "[1/5]  OpenViking..."
        python "$SCRIPT_DIR/import_to_ov.py" --no-user-agent-id --input "$INPUT_FILE" $FORCE_INGEST_ARG $SAMPLE_ARG
    fi

else
    echo "[1/5] ..."
fi

echo "[2/5]  QA ..."
python "$SCRIPT_DIR/eval.py" qa "$INPUT_FILE" --token "$GATEWAY_TOKEN" $SAMPLE_ARG --parallel 15 --output "${OUTPUT_CSV%.csv}"

echo "[3/5] ..."
python "$SCRIPT_DIR/judge.py" --input "$OUTPUT_CSV" --parallel 40

echo "[4/5] ..."
python "$SCRIPT_DIR/stat_judge_result.py" --input "$OUTPUT_CSV"

echo "[5/5] !"
echo ": $OUTPUT_CSV"
