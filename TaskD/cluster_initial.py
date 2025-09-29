import argparse
from openai import OpenAI
import pandas as pd
from shirty.client import ShirtyClient
from tqdm import tqdm

# Set up command line argument parsing
parser = argparse.ArgumentParser(description='Cluster terms using ShirtyClient.')
parser.add_argument('--folder', type=str, required=True, help='Folder containing the terms file.')
parser.add_argument('--output_filename', type=str, required=True, help='Base filename for output data.')
parser.add_argument('--data_filename', type=str, required=True, help='Base filename for type data')
parser.add_argument('--api_key', type=str, required=True, help='API key for ShirtyClient.')
args = parser.parse_args()

# Read terms from a file
terms_filename = args.folder + args.data_filename  # Specify the filename containing terms
with open(terms_filename, 'r') as file:
    terms = file.read().splitlines()  # Read lines and strip newline characters

# Determine the number of terms to process
total_terms = len(terms)
first_call_count = 500  # First call with a tenth of the terms
print("Calling on:", first_call_count)
remaining_terms = terms[first_call_count:]  # Remaining terms for subsequent calls

# Create the prompt for the first call
first_terms_list = ' | '.join(terms[:first_call_count])  # First tenth of terms
prompt = f'Cluster all of these terms. Give me what cluster every term would be in, use descriptive names for the clusters. Format it as "term | cluster" and return nothing else:\n{first_terms_list}'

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

# Get the response for the first call
response = completion.choices[0].message.content.strip()

# Write the output to a file
output_filename = args.output_filename 
with open(output_filename, 'w') as output_file:
    output_file.write(response)

print(f"Output written to {output_filename}")

# Extract cluster names from the first response
cluster_mapping = {}
for line in response.splitlines():
    try:
        term, cluster = line.split(' | ')
        cluster_mapping[term.strip()] = cluster.strip()
    except:
        print("Unable to split:", line)

# Use a set for unique clusters
unique_clusters = set(cluster_mapping.values())
previous_clusters = unique_clusters  # Keep it as a set

# Process the remaining terms in chunks
chunk_size = 400
for i in tqdm(range(0, len(remaining_terms), chunk_size)):
    chunk = remaining_terms[i:i + chunk_size]
    chunk_terms_list = ' | '.join(chunk)  # Join the current chunk of terms

    # Include previous cluster names in the prompt
    previous_clusters_str = ' | '.join(previous_clusters)  # Join unique clusters with a pipe
    prompt = f'Cluster all of these terms given the following cluster names: {previous_clusters_str}, you may add a few clusters if necessary. Return what cluster every term would be in. Format it as "term | cluster" and return nothing else:\n{chunk_terms_list}'

    completion = client.chat.completions.create(
        model="meta-llama/Llama-3.2-90B-Vision-Instruct",
        messages=[
            {"role": "user", "content": prompt},
        ],
        timeout=300.0,
        max_tokens=10000,
    )

    # Get the response for the current chunk
    response = completion.choices[0].message.content.strip()

    # Write the output to the same file
    with open(output_filename, 'a') as output_file:  # Append to the existing file
        output_file.write(response + '\n')

    # Update the cluster mapping with new responses
    for line in response.splitlines():
        try:
            term, cluster = line.split(' | ')
            cluster_mapping[term.strip()] = cluster.strip()
        except:
            print("Error splitting line: ", line)
    
    # Update unique clusters with new clusters from the current response
    new_clusters = {
        cluster.strip() 
        for line in response.splitlines() 
        if ' | ' in line  # Check if the line contains the delimiter
        for _, cluster in [line.split(' | ')]  # Split and extract the cluster
    }

    unique_clusters.update(new_clusters)  # Update unique clusters
    previous_clusters = unique_clusters  # Keep previous_clusters as a set

print(f"Final output written to {output_filename}")