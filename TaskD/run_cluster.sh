#!/bin/bash

# Define variables for file paths and parameters
TESTTRAIN="train"
FOLDER="../../LLMs4OL-Challenge/2025/TaskD-NonTaxonomicRE/foodon/${TESTTRAIN}/"
DATASET="foodon"
API_KEY="YOUR_API_KEY"  # Replace with your actual API key

# Step 1: Clustering
python cluster_initial.py --folder $FOLDER --data_filename "${DATASET}_${TESTTRAIN}_re_types.txt" --api_key $API_KEY --output_filename "${DATASET}_cluster.csv"

# Step 2: Generate Edges
python cluster_to_full_links.py --input_csv "${DATASET}_cluster.csv"  --relations_file "${DATASET}_${TESTTRAIN}_re_relations.txt" --output_csv "${DATASET}_${TESTTRAIN}_full_potential_edges.csv" --folder $FOLDER

# Step 3: Calculate Probabilities
python remove_edges.py --filename "${DATASET}_${TESTTRAIN}_full_potential_edges.csv" --data $DATASET --api_key $API_KEY --output_filename "${DATASET}_probs.csv"

# Step 4: Evaluate Results
python evaluate_results_script.py --gen_filename "${DATASET}_probs.csv" --true_data_file "${FOLDER}${DATASET}_${TESTTRAIN}_re_pairs.json" --dataset $DATASET

echo "All steps completed successfully."
