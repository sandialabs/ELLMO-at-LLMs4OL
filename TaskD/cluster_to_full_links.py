import argparse
import pandas as pd
from collections import defaultdict

# Set up command line argument parsing
parser = argparse.ArgumentParser(description='Process terms and clusters to create potential edges.')
parser.add_argument('--input_csv', type=str, required=True, help='Input CSV file containing terms and clusters.')
parser.add_argument('--relations_file', type=str, required=True, help='Text file containing links.')
parser.add_argument('--output_csv', type=str, required=True, help='Output CSV file for potential edges.')
parser.add_argument('--folder', type=str, required=True, help='Folder containing the relations file.')
args = parser.parse_args()

# Read the terms and clusters from the CSV file with the correct delimiter
terms_df = pd.read_csv(args.input_csv, header=None, names=['Term', 'Cluster'], delimiter='|')

# Strip whitespace from the terms and clusters
terms_df['Term'] = terms_df['Term'].str.strip()
terms_df['Cluster'] = terms_df['Cluster'].str.strip()

# Read the links from the text file
with open(args.folder + args.relations_file, 'r') as f:
    links = [line.strip() for line in f if line.strip()]

# Group terms by cluster
clusters = defaultdict(list)
for index, row in terms_df.iterrows():
    clusters[row['Cluster']].append(row['Term'])

# Create a structure to hold the output
output = []

# Use a set to track unique terms
unique_terms = set()

# Iterate through each cluster and create Node1, Link1, Node2 for each node in the cluster
for cluster, terms in clusters.items():
    for term in terms:
        if term not in unique_terms:  # Check if the term is unique
            unique_terms.add(term)  # Add the term to the set of unique terms
            for link in links:
                for other_term in terms:
                    if term != other_term:  # Avoid self-linking
                        # Create both combinations
                        output.append({'Node1': term, 'Edge': link, 'Node2': other_term})
                        output.append({'Node1': other_term, 'Edge': link, 'Node2': term})

# Convert output to DataFrame for better visualization (optional)
output_df = pd.DataFrame(output)

# Print the output
print(output_df)

# Optionally, save the output to a CSV file
output_df.to_csv(args.output_csv, index=False)