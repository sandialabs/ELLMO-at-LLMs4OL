#!/bin/bash

DOMAIN="scholarly" # or "engineering"
MODEL="mistral-small3.1:24b-instruct-2503-q8_0"
FT_MODEL="models/bert_3class_scholarly"
ELEMENTS_PROMPT="PROMPT2_SCHOLARLY"

python classification_procedure.py \
    --domain "$DOMAIN" \
    --elements-prompt "$ELEMENTS_PROMPT" \
    --ft-model "$FT_MODEL" \
    --time-limit 60 \
    --temperature 0.0 \
    --model "$MODEL" \
    # --test