# Silvaco Code Generation Model

## Setup Instructions

### 1. Environment Setup
```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Model Download
Download the trained model from [provide link or instructions]

### 3. Running Inference
```bash
python inference.py --instruction "Your circuit description here"
```

### 4. Running Benchmark
```bash
python run_benchmark.py
```

## Model Details
- Base Model: Qwen3-0.6B
- Parameters: 600M
- Training Data: 570 Silvaco circuit examples
- Fine-tuning Method: LoRA (r=16)

## Benchmark Results
- Syntax Correctness: XX/100
- Semantic Accuracy: XX/100
- Completeness: XX/100
- Code Quality: XX/100
- **Overall Score: XX/100**

## File Structure
```
silvaco-code-gen/
├── train.py                      # Training script
├── run_benchmark.py              # Benchmark evaluation
├── evaluation_metrics.py         # Metric implementations
├── benchmark_test_cases.json     # Test cases
├── benchmark_results.json        # Results
├── silvaco-model-final/          # Trained model
├── technical_report.pdf          # Report
└── README.md                     # This file
```

## Usage Example
```python
from transformers import AutoModelForCausalLM, AutoTokenizer

model = AutoModelForCausalLM.from_pretrained("./silvaco-model-final")
tokenizer = AutoTokenizer.from_pretrained("./silvaco-model-final")

instruction = "Design a simple inverter amplifier..."
# [Generation code here]
```