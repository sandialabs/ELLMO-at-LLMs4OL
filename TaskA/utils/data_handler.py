from typing import List

import json


class DataHandler():
    """
    A utility class for handling data operations including reading training data,
    ground truth files, and writing output files.
    """

    def __init__(self):
        pass


    def read_training_data(self, file_path):
        """
        Read training data from a JSONL file.
        
        Args:
            file_path: Path to the JSONL file containing training data.
            
        Returns:
            List of dictionaries parsed from JSON lines.
        """
        data = []
        with open(file_path, 'r') as file:
            for line in file:
                data.append(json.loads(line))
        return data


    def read_ground_truth_files(self, terms_file: str, types_file: str):
        """
        Load ground truth terms and types from separate text files.
        
        Args:
            terms_file: Path to file containing ground truth terms (one per line).
            types_file: Path to file containing ground truth types (one per line).
            
        Returns:
            Tuple containing (ground_truth_terms, ground_truth_types) as sets.
        """
        ground_truth_terms = set()
        ground_truth_types = set()
        
        with open(terms_file, 'r', encoding='utf-8') as f:
            for line in f:
                term = line.strip()
                if term:  # Skip empty lines
                    ground_truth_terms.add(term)
        print(f"Loaded {len(ground_truth_terms)} ground truth terms from {terms_file}")
        
        # Load ground truth types
        with open(types_file, 'r', encoding='utf-8') as f:
            for line in f:
                term_type = line.strip()
                if term_type:  # Skip empty lines
                    ground_truth_types.add(term_type)
        print(f"Loaded {len(ground_truth_types)} ground truth types from {types_file}")
        
        return ground_truth_terms, ground_truth_types


    def write_to_file(self, out_fp: str, items: List[str], mode: str = 'w'):
        """
        Write a list of items to a file, one item per line.
        
        Args:
            out_fp: Output file path.
            items: List of strings to write.
            mode: File opening mode (default: 'w').
        """
        with open(out_fp, mode) as f:
            for item in items:
                f.write(item + '\n')