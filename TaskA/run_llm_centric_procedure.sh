#!/bin/bash

DOMAIN="scholarly"  # or "engineering"
MODEL="mistral-small3.1:24b-instruct-2503-q8_0"
TERMS_PROMPT="PROMPT8"
TYPES_PROMPT="PROMPT1"

python llm_centric_procedure.py \
    --domain "$DOMAIN" \
    --terms-prompt "$TERMS_PROMPT" \
    --types-prompt "$TYPES_PROMPT" \
    --time-limit 60 \
    --temperature 0.0 \
    --model "$MODEL" \
    # --test