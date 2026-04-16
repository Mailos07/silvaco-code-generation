# prepare_data.py
"""
Data exploration and preparation script for Silvaco code generation project.
This script:
1. Loads and explores the training dataset
2. Analyzes circuit types and distributions
3. Splits data into training and validation sets
"""

import json
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from collections import Counter

def load_and_explore_data(filepath='silvaco_dataset_train.json'):
    """Step 1.2: Load and explore the dataset"""
    print("=" * 60)
    print("STEP 1: Loading and Exploring Dataset")
    print("=" * 60)
    
    # Load the training data
    with open(filepath, 'r') as f:
        data = json.load(f)
    
    print(f"\nTotal samples: {len(data)}")
    
    # Analyze sample lengths
    instruction_lengths = [len(sample['instruction']) for sample in data]
    output_lengths = [len(sample['output']) for sample in data]
    
    print(f"Avg instruction length: {sum(instruction_lengths)/len(instruction_lengths):.0f} chars")
    print(f"Max instruction length: {max(instruction_lengths)} chars")
    print(f"Min instruction length: {min(instruction_lengths)} chars")
    
    print(f"\nAvg output length: {sum(output_lengths)/len(output_lengths):.0f} chars")
    print(f"Max output length: {max(output_lengths)} chars")
    print(f"Min output length: {min(output_lengths)} chars")
    
    # Examine a few samples
    print("\n" + "-" * 60)
    print("Sample Examples:")
    print("-" * 60)
    for i in range(3):
        print(f"\n--- Sample {i+1} ---")
        print(f"Instruction: {data[i]['instruction'][:200]}...")
        print(f"Output: {data[i]['output'][:200]}...")
    
    return data

def analyze_circuit_types(data):
    """Step 1.3: Extract circuit types from dataset"""
    print("\n" + "=" * 60)
    print("STEP 2: Analyzing Circuit Types")
    print("=" * 60)
    
    # Define keywords to search for
    keywords = ['VCO', 'LNA', 'Mixer', 'Amplifier', 'Oscillator', 
                'Filter', 'Op-Amp', 'ADC', 'DAC', 'PLL', 
                'Inverter', 'Comparator', 'Voltage Regulator']
    
    circuit_types = {}
    
    for sample in data:
        instruction = sample['instruction'].lower()
        for keyword in keywords:
            if keyword.lower() in instruction:
                circuit_types[keyword] = circuit_types.get(keyword, 0) + 1
    
    # Sort by frequency
    sorted_types = sorted(circuit_types.items(), key=lambda x: x[1], reverse=True)
    
    print("\nCircuit Type Distribution:")
    print("-" * 40)
    for circuit_type, count in sorted_types:
        percentage = (count / len(data)) * 100
        print(f"{circuit_type:20s}: {count:4d} ({percentage:5.1f}%)")
    
    # Create visualization
    if sorted_types:
        plt.figure(figsize=(12, 6))
        types, counts = zip(*sorted_types[:10])  # Top 10
        plt.barh(types, counts)
        plt.xlabel('Count')
        plt.title('Top 10 Circuit Types in Dataset')
        plt.tight_layout()
        plt.savefig('circuit_type_distribution.png')
        print("\n✓ Visualization saved as 'circuit_type_distribution.png'")
    
    return circuit_types

def split_dataset(data, test_size=0.2, random_state=42):
    """Step 2.1: Split dataset into train and validation"""
    print("\n" + "=" * 60)
    print("STEP 3: Splitting Dataset")
    print("=" * 60)
    
    # Split: 80% train, 20% validation
    train_data, val_data = train_test_split(
        data, 
        test_size=test_size, 
        random_state=random_state
    )
    
    print(f"\nTraining samples:   {len(train_data)} ({(1-test_size)*100:.0f}%)")
    print(f"Validation samples: {len(val_data)} ({test_size*100:.0f}%)")
    
    # Save splits
    with open('train_split.json', 'w') as f:
        json.dump(train_data, f, indent=2)
    
    with open('val_split.json', 'w') as f:
        json.dump(val_data, f, indent=2)
    
    print("\n✓ Splits saved:")
    print("  - train_split.json")
    print("  - val_split.json")
    
    return train_data, val_data

def generate_statistics_report(data, train_data, val_data):
    """Generate a comprehensive statistics report"""
    print("\n" + "=" * 60)
    print("STEP 4: Generating Statistics Report")
    print("=" * 60)
    
    stats = {
        "total_samples": len(data),
        "train_samples": len(train_data),
        "val_samples": len(val_data),
        "avg_instruction_length": sum(len(s['instruction']) for s in data) / len(data),
        "avg_output_length": sum(len(s['output']) for s in data) / len(data),
    }
    
    # Estimate token counts (rough approximation: 4 chars per token)
    stats["avg_instruction_tokens"] = stats["avg_instruction_length"] / 4
    stats["avg_output_tokens"] = stats["avg_output_length"] / 4
    stats["avg_total_tokens"] = stats["avg_instruction_tokens"] + stats["avg_output_tokens"]
    
    # Save report
    with open('dataset_statistics.json', 'w') as f:
        json.dump(stats, f, indent=2)
    
    print("\nDataset Statistics:")
    print("-" * 40)
    for key, value in stats.items():
        if 'length' in key or 'tokens' in key:
            print(f"{key:30s}: {value:.0f}")
        else:
            print(f"{key:30s}: {value}")
    
    print("\n✓ Statistics saved as 'dataset_statistics.json'")

def main():
    """Main execution function"""
    print("\n" + "=" * 60)
    print("Silvaco Dataset Preparation Pipeline")
    print("=" * 60)
    
    # Step 1.2: Load and explore
    data = load_and_explore_data('silvaco_dataset_train.json')
    
    # Step 1.3: Analyze circuit types
    circuit_types = analyze_circuit_types(data)
    
    # Step 2.1: Split dataset
    train_data, val_data = split_dataset(data, test_size=0.2)
    
    # Generate comprehensive report
    generate_statistics_report(data, train_data, val_data)
    
    print("\n" + "=" * 60)
    print("Data Preparation Complete!")
    print("=" * 60)
    print("\nGenerated Files:")
    print("  1. train_split.json       - Training data (570 samples)")
    print("  2. val_split.json         - Validation data (143 samples)")
    print("  3. dataset_statistics.json - Statistical summary")
    print("  4. circuit_type_distribution.png - Visualization")
    print("\nNext Steps:")
    print("  - Review the statistics")
    print("  - Examine the data splits")
    print("  - Proceed to model training (train.py)")
    print("=" * 60 + "\n")

if __name__ == "__main__":
    main()