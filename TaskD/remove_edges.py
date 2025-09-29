import argparse
from openai import OpenAI
from sklearn.metrics import precision_score, recall_score, f1_score
from shirty.client import ShirtyClient
from tqdm import tqdm
import csv
import pandas as pd

# Set up command line argument parsing
parser = argparse.ArgumentParser(description='Process some data.')
parser.add_argument('--data', type=str, required=True, help='The data identifier (e.g., "sweet").')
parser.add_argument('--api_key', type=str, required=True, help='API key for ShirtyClient.')
parser.add_argument('--filename', type=str,required=True, help='The filename for all potential links' )
parser.add_argument('--output_filename', type=str,required=True, help='The filename for the output' )

args = parser.parse_args()

# Read in all pairs from CSV
data = args.data
filename = args.filename
# data_filename = "all_potential_" + data + "_train"
all_pairs = pd.read_csv(filename)
print("Read in files")

# Specify the chunk size
chunk_size = 50
structured_data = []

# Specify the filename
filename = args.output_filename

# Write to CSV file
with open(filename, mode='w', newline='') as file:
    writer = csv.writer(file)
    # Write the header
    writer.writerow(["Node1", "EdgeType", "Node2", "Probability"])
    # Process the DataFrame in chunks
    start_chunk = (480 + 1611) * chunk_size  # Calculate the starting index based on chunk size

    for start in tqdm(range(start_chunk, len(all_pairs), chunk_size), desc="Processing chunks"):
        end = min(start + chunk_size, len(all_pairs))
        chunk = all_pairs.iloc[start:end]

        # Create the connections string for the prompt
        connections = "\n".join([f"{row['Node1']},{row['Edge']},{row['Node2']}" for _, row in chunk.iterrows()])

        # Create the prompt
        prompt = f"Please provide a list in CSV format how likely each of these connections are. " \
                 f"The potential connections are: {connections}. " \
                 f"Give ONLY the csv format back as Node1, EdgeType, Node2, probability. " \
                 f"Use no extra words and make sure it is in valid csv form."

        # Initialize ShirtyClient with the provided API key
        client = ShirtyClient(api_key=args.api_key)
        completion = client.chat.completions.create(
            model="meta-llama/Llama-3.2-90B-Vision-Instruct",
            messages=[
                {"role": "user", "content": prompt},
            ],
            timeout=300.0,
            max_tokens=10000,
        )

        response = completion.choices[0].message.content.strip()

        # Split the string into rows based on the newline character
        data_rows = response.strip().split('\n')

        # Group the data into tuples of (Node1, EdgeType, Node2, Probability)
        for row in data_rows:
            if row:  # Ensure the row is not empty
                parts = row.split(',')
                if len(parts) == 4:  # Ensure there are enough elements for a complete row
                    node1 = parts[0].strip().strip('"')
                    edge_type = parts[1].strip().strip('"')
                    node2 = parts[2].strip().strip('"')
                    probability = parts[3].strip().strip('"')
                    new_dat = (node1, edge_type, node2, probability)
                    structured_data.append([node1, edge_type, node2, probability])
                    # Write the data
                    writer.writerow(new_dat)

print(f"Probabilities saved to {filename}")
