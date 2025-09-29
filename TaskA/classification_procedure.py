from utils.data_handler import DataHandler
from utils.llm import LLM
from utils.metrics import Metrics
from prompts import extract_elements_prompt

from transformers import pipeline
from transformers import AutoTokenizer, AutoModelForSequenceClassification

import argparse
import torch

# Get arguments
parser = argparse.ArgumentParser()
parser.add_argument('--domain', type=str, required=True, help="Domain of the training and ground truth data (engineering, scholarly)")
parser.add_argument('--test', action='store_true', help="A flag that will run the training dataset if the flag is not input and the test dataset the flag is input")
parser.add_argument('--elements-prompt', type=str, default="PROMPT2_ENGINEERING", help="Name of the prompt to use to get the terms and types")
parser.add_argument('--model', type=str, default="mistral-small3.1:24b-instruct-2503-q8_0", help="LLM model to infer terms/types")
parser.add_argument('--ft-model', type=str, default="models/bert_3class_engineering", help="Fine-tuned model to classify terms/types")
parser.add_argument('--time-limit', type=int, default=9999999, help="Time limit for ollama to complete the query; will retry with 0.1 higher temperature if the limit is reached")
parser.add_argument('--temperature', type=float, default=0.0, help="Temperature for the model")
args = parser.parse_args()

# Create instances for utilities
data_handler = DataHandler()
llm = LLM()
metrics = Metrics()

# Get data
if args.test == False:
    training_data = data_handler.read_training_data(file_path=f"data/{args.domain}/train/documents.jsonl")
    ground_truth_terms, ground_truth_types = data_handler.read_ground_truth_files(terms_file=f"data/{args.domain}/train/terms.txt", types_file=f"data/{args.domain}/train/types.txt")
else:
    training_data = data_handler.read_training_data(file_path=f"data/{args.domain}/test/text2onto_{args.domain}_test_documents.jsonl")
    ground_truth_terms, ground_truth_types = data_handler.read_ground_truth_files(terms_file=f"data/{args.domain}/test/terms.txt", types_file=f"data/{args.domain}/test/types.txt")

# Run through the dataset to get all terms and types
prompt = getattr(extract_elements_prompt, args.elements_prompt)
all_extracted_elements = llm.extract_elements(
    training_data=training_data,
    model=args.model,
    prompt=prompt,
    time_limit=args.time_limit,
    temperature=args.temperature
)

# Classify each phrase into a term or type or both
tokenizer = AutoTokenizer.from_pretrained(args.ft_model)
classification_model = AutoModelForSequenceClassification.from_pretrained(args.ft_model)
classification_model.eval()    # Set to evaluation mode

classifier = pipeline(
    "text-classification",
    model=args.ft_model,
    tokenizer=args.ft_model,
    device=0 if torch.cuda.is_available() else -1  # Use GPU if available
)

results = classifier(all_extracted_elements)

# Separate phrases based on classification
predicted_terms = []
predicted_types = []
predicted_neither = []

for i, (phrase, result) in enumerate(zip(all_extracted_elements, results)):
    label = result['label']
    score = result['score']
    
    # Add to appropriate lists based on classification
    if label == 'term':
        predicted_terms.append(phrase)
    elif label == 'type':
        predicted_types.append(phrase)
    elif label == 'both':
        predicted_terms.append(phrase)
        predicted_types.append(phrase)
    elif label == 'neither':
        predicted_neither.append(phrase)
print(f'Ignored elements: {len(predicted_neither)}')

# Calculate and save terms metrics
print("\nCalculating terms evaluation metrics...")
terms_metrics = metrics.calculate_metrics(predicted_terms, ground_truth_terms)
metrics.write_metrics(
    metrics=terms_metrics,
    out_fp=f"output/metrics/terms_classification_{args.domain}_{args.model}_{args.elements_prompt}.txt",
    task_name="TERMS"
)

# Save predicted terms to file
data_handler.write_to_file(
    items=predicted_terms,
    out_fp=f"output/terms_classification_{args.domain}_{args.model}_{args.elements_prompt}.txt"
)

# Calculate and save types metrics
print("\nCalculating types evaluation metrics...")
types_metrics = metrics.calculate_metrics(predicted_types, ground_truth_types)
metrics.write_metrics(
    metrics=types_metrics,
    out_fp=f"output/metrics/types_classification_{args.domain}_{args.model}_{args.elements_prompt}.txt",
    task_name="TYPES"
)

# Save predicted types to file
data_handler.write_to_file(
    items=predicted_types,
    out_fp=f"output/types_classification_{args.domain}_{args.model}_{args.elements_prompt}.txt"
)

# Calculate and save overall metrics
print("\nCalculating overall evaluation metrics...")
all_predicted = set(predicted_terms) | set(predicted_types)
all_ground_truth = ground_truth_terms | ground_truth_types
overall_metrics = metrics.calculate_metrics(all_predicted, all_ground_truth)
metrics.write_metrics(
    metrics=overall_metrics,
    out_fp=f"output/metrics/overall_classification_{args.domain}_{args.model}_{args.elements_prompt}.txt",
    task_name="OVERALL"
)

# Save predicted elements to file
data_handler.write_to_file(
    items=all_predicted,
    out_fp=f"output/overall_classification_{args.domain}_{args.model}_{args.elements_prompt}.txt"
)