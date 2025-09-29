from utils.data_handler import DataHandler
from utils.llm import LLM
from utils.metrics import Metrics
from prompts import extract_terms_prompt
from prompts import extract_types_prompt

import argparse
import os

# Get arguments
parser = argparse.ArgumentParser()
parser.add_argument('--domain', type=str, required=True, help="Domain of the training and ground truth data (engineering, scholarly)")
parser.add_argument('--test', action='store_true', help="A flag that will run the training dataset if the flag is not input and the test dataset the flag is input")
parser.add_argument('--terms-prompt', type=str, default="PROMPT8", help="Name of the prompt to use to get the terms")
parser.add_argument('--types-prompt', type=str, default="PROMPT1", help="Name of the prompt to use to get the terms")
parser.add_argument('--model', type=str, default="mistral-small3.1:24b-instruct-2503-q8_0", help="Model to run on ollama")
parser.add_argument('--time-limit', type=int, default=9999999, help="Time limit for ollama to complete the query; will retry with 0.1 higher temperature if the limit is reached")
parser.add_argument('--temperature', type=float, default=0.0, help="Temperature for the model")
args = parser.parse_args()

# Create instances for utilities
data_handler = DataHandler()
llm = LLM()
metrics = Metrics()

# Make sure output folders are created
os.makedirs("output", exist_ok=True)
os.makedirs("output/metrics", exist_ok=True)

# Get data
if args.test == False:
    training_data = data_handler.read_training_data(file_path=f"data/{args.domain}/train/documents.jsonl")
    ground_truth_terms, ground_truth_types = data_handler.read_ground_truth_files(terms_file=f"data/{args.domain}/train/terms.txt", types_file=f"data/{args.domain}/train/types.txt")
else:
    training_data = data_handler.read_training_data(file_path=f"data/{args.domain}/test/text2onto_{args.domain}_test_documents.jsonl")
    ground_truth_terms, ground_truth_types = data_handler.read_ground_truth_files(terms_file=f"data/{args.domain}/test/terms.txt", types_file=f"data/{args.domain}/test/types.txt")

# Run through the dataset to get all terms
prompt = getattr(extract_terms_prompt, args.terms_prompt)
all_extracted_terms = llm.extract_elements(
    training_data=training_data,
    model=args.model,
    prompt=prompt,
    time_limit=args.time_limit,
    temperature=args.temperature
)

# Run through the dataset to get all types
prompt = getattr(extract_types_prompt, args.types_prompt)
all_extracted_types = llm.extract_elements(
    training_data=training_data,
    model=args.model,
    prompt=prompt,
    time_limit=args.time_limit,
    temperature=args.temperature
)

# Calculate and save terms metrics
print("\nCalculating terms evaluation metrics...")
terms_metrics = metrics.calculate_metrics(all_extracted_terms, ground_truth_terms)
metrics.write_metrics(
    metrics=terms_metrics,
    out_fp=f"output/metrics/terms_llm_centric_{args.domain}_{args.model}_{args.terms_prompt}.txt",
    task_name="TERMS"
)

# Save predicted terms to file
data_handler.write_to_file(
    items=all_extracted_terms,
    out_fp=f"output/terms_llm_centric_{args.domain}_{args.model}_{args.terms_prompt}.txt"
)

# Calculate and save types metrics
print("\nCalculating types evaluation metrics...")
types_metrics = metrics.calculate_metrics(all_extracted_types, ground_truth_types)
metrics.write_metrics(
    metrics=types_metrics,
    out_fp=f"output/metrics/types_llm_centric_{args.domain}_{args.model}_{args.types_prompt}.txt",
    task_name="TYPES"
)

# Save predicted types to file
data_handler.write_to_file(
    items=all_extracted_types,
    out_fp=f"output/types_llm_centric_{args.domain}_{args.model}_{args.types_prompt}.txt"
)