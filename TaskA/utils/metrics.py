class Metrics():
    """Calculate precision, recall, and F1 scores for predicted vs ground truth items."""

    def __init__(self):
        pass

    
    def calculate_metrics(self, predicted_items, ground_truth_items):
        """
        Calculate precision, recall, and F1 score for any set of predicted vs ground truth items.
        Can be used for both terms and types evaluation.
        
        Args:
            predicted_items: List or set of predicted items (terms or types)
            ground_truth_items: Set of ground truth items (terms or types)
        """
        # Convert to sets for easier comparison
        predicted_set = set(predicted_items) if isinstance(predicted_items, list) else predicted_items
        ground_truth_set = set(ground_truth_items) if isinstance(ground_truth_items, list) else ground_truth_items
        
        # Calculate metrics
        true_positives = len(predicted_set & ground_truth_set)
        false_positives = len(predicted_set - ground_truth_set)
        false_negatives = len(ground_truth_set - predicted_set)
        
        # Calculate precision, recall, F1
        precision = true_positives / (true_positives + false_positives) if (true_positives + false_positives) > 0 else 0
        recall = true_positives / (true_positives + false_negatives) if (true_positives + false_negatives) > 0 else 0
        f1 = 2 * (precision * recall) / (precision + recall) if (precision + recall) > 0 else 0
        
        return {
            'precision': precision,
            'recall': recall,
            'f1': f1,
            'true_positives': true_positives,
            'false_positives': false_positives,
            'false_negatives': false_negatives,
            'predicted_count': len(predicted_set),
            'ground_truth_count': len(ground_truth_set),
            'correctly_predicted': list(predicted_set & ground_truth_set),
            'missed_items': list(ground_truth_set - predicted_set),
            'incorrect_items': list(predicted_set - ground_truth_set)
        }


    def write_metrics(self, metrics, out_fp, task_name="ITEMS"):
        """
        Write evaluation metrics to a text file in a readable format.
        
        Args:
            metrics: Dictionary containing calculated metrics
            filename: Path to the output text file
            task_name: String to identify the task (e.g., "TERMS", "TYPES")
        """
        with open(out_fp, 'w') as f:
            f.write(f"{task_name} EXTRACTION PERFORMANCE:\n")
            f.write("=" * 50 + "\n")
            f.write(f"Precision: {metrics['precision']:.4f} ({metrics['true_positives']}/{metrics['true_positives'] + metrics['false_positives']})\n")
            f.write(f"Recall:    {metrics['recall']:.4f} ({metrics['true_positives']}/{metrics['true_positives'] + metrics['false_negatives']})\n")
            f.write(f"F1 Score:  {metrics['f1']:.4f}\n")
            f.write(f"Support:   {metrics['ground_truth_count']} ground truth {task_name.lower()}\n")
            f.write(f"Predicted: {metrics['predicted_count']} {task_name.lower()}\n")
            
            if metrics['correctly_predicted']:
                f.write(f"\nCorrectly predicted {task_name.lower()}:\n")
                for item in metrics['correctly_predicted']:
                    f.write(f"  ✓ {item}\n")
            
            if metrics['missed_items']:
                f.write(f"\nMissed {task_name.lower()}:\n")
                for item in metrics['missed_items']:
                    f.write(f"  ✗ {item}\n")
            
            if metrics['incorrect_items']:
                f.write(f"\nIncorrectly predicted {task_name.lower()}:\n")
                for item in metrics['incorrect_items']:
                    f.write(f"  ? {item}\n")
            
            f.write("=" * 50 + "\n")