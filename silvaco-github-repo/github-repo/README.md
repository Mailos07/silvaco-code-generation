# Silvaco SPICE Code Generation using Transformer Models

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Transformers](https://img.shields.io/badge/🤗-Transformers-orange)](https://huggingface.co/transformers/)

> **Fine-tuning transformer models to automatically generate Silvaco SPICE netlists from natural language circuit design specifications**

## 🎯 Project Overview

This project demonstrates how transformer-based language models can be fine-tuned to generate syntactically correct and semantically accurate SPICE code for semiconductor device simulation. Given a natural language description of an analog/RF circuit, the model generates complete Silvaco SPICE netlists including component definitions, subcircuits, analysis commands, and simulation parameters.

**Example:**
```
Input: "Design a simple voltage-controlled oscillator using a ring oscillator 
        topology with 3 inverter stages operating at 1GHz..."

Output: [Complete Silvaco SPICE netlist with MOSFET definitions, 
         subcircuits, harmonic balance analysis, etc.]
```

---

## ✨ Key Features

- 🔧 **Parameter-Efficient Fine-Tuning**: Uses LoRA (Low-Rank Adaptation) to reduce trainable parameters by 99%
- 📊 **Comprehensive Evaluation**: Custom metrics for syntax, semantics, completeness, and code quality
- 🎓 **Educational**: Built as a learning project for transformer applications in hardware design
- 🚀 **Production-Ready**: Includes data preprocessing, training pipeline, and inference scripts
- 📈 **Benchmark Suite**: 20+ diverse test cases covering VCOs, LNAs, mixers, and amplifiers

---

## 🏗️ Architecture

**Base Model**: Qwen2.5-0.5B (500M parameters)  
**Fine-tuning Method**: LoRA with r=16, alpha=32  
**Training Data**: 713 instruction-code pairs from Silvaco documentation  
**Context Length**: 2048 tokens  
**Trainable Parameters**: ~4.7M (0.94% of total)

### Training Configuration

```python
LoRAConfig:
  - rank (r): 16
  - alpha: 32
  - dropout: 0.05
  - target_modules: ["q_proj", "v_proj"]
  
TrainingArguments:
  - epochs: 3
  - batch_size: 2 (per device)
  - gradient_accumulation: 4 steps
  - learning_rate: 5e-5
  - warmup_steps: 100
  - fp16: True
```

---

## 📁 Repository Structure

```
silvaco-code-generation/
├── README.md                      # This file
├── requirements.txt               # Python dependencies
├── setup.py                       # Package installation
├── .gitignore                    # Git ignore rules
│
├── data/
│   ├── silvaco_dataset_train.json # Training dataset (713 samples)
│   └── README.md                  # Dataset documentation
│
├── src/
│   ├── prepare_data.py           # Data preprocessing and splitting
│   ├── train.py                  # Model training script
│   ├── inference.py              # Generation inference
│   └── evaluation_metrics.py     # Custom evaluation metrics
│
├── notebooks/
│   └── Silvaco_Training_Colab.ipynb  # Google Colab training notebook
│
├── benchmarks/
│   ├── benchmark_design.py       # Test case definitions
│   ├── run_benchmark.py          # Benchmark execution
│   └── benchmark_test_cases.json # Test suite
│
├── docs/
│   └── technical_report.md       # Detailed methodology and results
│
└── models/
    └── README.md                  # Model checkpoint documentation
```

---

## 🚀 Quick Start

### 1. Installation

```bash
# Clone the repository
git clone https://github.com/Mailos07/silvaco-code-generation.git
cd silvaco-code-generation

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Data Preparation

```bash
# Analyze dataset and create train/val splits
python src/prepare_data.py

# Output:
#   - train_split.json (570 samples, 80%)
#   - val_split.json (143 samples, 20%)
#   - dataset_statistics.json
#   - circuit_type_distribution.png
```

### 3. Training

```bash
# Train the model (requires GPU)
python src/train.py

# Monitor training:
#   - Logs every 50 steps
#   - Evaluates every 250 steps
#   - Saves checkpoints to ./silvaco-model/
#   - Final model saved to ./silvaco-model-final/
```

**Training Time**: ~2-3 hours on Google Colab T4 GPU

### 4. Inference

```python
from transformers import AutoModelForCausalLM, AutoTokenizer

# Load trained model
model = AutoModelForCausalLM.from_pretrained("./silvaco-model-final")
tokenizer = AutoTokenizer.from_pretrained("./silvaco-model-final")

# Format instruction
instruction = """Design a simple inverter amplifier with:
- NMOS input transistor (W=10um, L=0.5um)
- PMOS active load (W=5um, L=1um)
- 1.8V supply voltage
- Small-signal AC analysis from 1Hz to 10GHz
"""

prompt = f"### Instruction:\n{instruction}\n\n### Response:\n"

# Generate code
inputs = tokenizer(prompt, return_tensors="pt")
outputs = model.generate(
    **inputs,
    max_new_tokens=1024,
    temperature=0.7,
    top_p=0.9,
    do_sample=True
)

generated_code = tokenizer.decode(outputs[0], skip_special_tokens=True)
print(generated_code)
```

---

## 📊 Evaluation Metrics

Our custom evaluation framework assesses generated code across four dimensions:

### 1. Syntax Correctness (25% weight)
- Valid SPICE syntax
- Proper component formatting
- Correct command structure
- Valid node numbering

### 2. Semantic Accuracy (40% weight)
- Correct circuit topology
- Accurate parameter values
- Proper analysis directives
- Expected features present

### 3. Completeness (20% weight)
- All required components defined
- Subcircuit definitions included
- Analysis commands present
- Proper termination (.END statement)

### 4. Code Quality (15% weight)
- Multi-line formatting
- Meaningful naming conventions
- Proper indentation
- Inline comments

**Overall Score**: Weighted average of the four metrics

---

## 📈 Benchmark Results

Our benchmark suite includes 20+ diverse test cases covering:

| Circuit Type | Test Cases | Avg Score |
|-------------|-----------|-----------|
| VCO (Voltage-Controlled Oscillators) | 5 | XX/100 |
| LNA (Low-Noise Amplifiers) | 4 | XX/100 |
| Mixers (Gilbert Cell, Passive) | 3 | XX/100 |
| Amplifiers (Op-Amp, Differential) | 4 | XX/100 |
| Filters & Edge Cases | 4 | XX/100 |

**Overall Benchmark Score**: XX/100

> 📝 *Note: Scores will be updated after benchmark execution*

---

## 🎓 Technical Details

### Dataset Characteristics

- **Total Samples**: 713 instruction-code pairs
- **Source**: Silvaco user manuals and documentation
- **Average Instruction Length**: ~290 words (1,156 chars)
- **Average Code Length**: ~1,850 words (7,393 chars)
- **Circuit Types**: VCO, LNA, Mixer, Power Amplifier, Op-Amp, Filter

### Data Augmentation

The project includes 726 additional `.in` files from Silvaco examples that can be used for:
- Creating additional training samples
- Validating model understanding
- Expanding circuit type coverage

### Model Selection Rationale

**Why Qwen2.5-0.5B?**
1. ✅ 2048 token context (sufficient for most circuits)
2. ✅ 500M parameters (under 1B constraint)
3. ✅ Strong code generation capabilities
4. ✅ Efficient training with LoRA
5. ✅ Fast inference for real-time generation

**Alternatives considered**: GPT-2 (117M-1.5B), TinyLlama (1.1B), DistilGPT-2 (82M)

---

## 🛠️ Development

### Running Tests

```bash
# Run benchmark evaluation
python benchmarks/run_benchmark.py

# Run specific test case
python benchmarks/run_benchmark.py --test_id test_001
```

### Training in Google Colab

For users without local GPU:

1. Open `notebooks/Silvaco_Training_Colab.ipynb`
2. Upload to Google Colab
3. Enable GPU runtime (Runtime → Change runtime type → GPU)
4. Run all cells

---

## 📚 Dataset

The training dataset (`silvaco_dataset_train.json`) contains 713 samples with structure:

```json
{
  "instruction": "Natural language circuit design specification...",
  "input": "",
  "output": "Complete Silvaco SPICE netlist code..."
}
```

**License**: Educational use only (sourced from Silvaco documentation)

---

## 🤝 Contributing

Contributions are welcome! Areas for improvement:

- [ ] Expand benchmark test cases
- [ ] Add support for additional SPICE dialects
- [ ] Implement multi-objective optimization
- [ ] Create web interface for generation
- [ ] Add visualization of generated circuits

---

## 📖 Citation

If you use this work in your research, please cite:

```bibtex
@misc{mailos2025silvaco,
  author = {Blessings Sindiso Mailos},
  title = {Silvaco SPICE Code Generation using Transformer Models},
  year = {2025},
  publisher = {GitHub},
  url = {https://github.com/Mailos07/silvaco-code-generation}
}
```

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

**Dataset License**: Educational use only (Silvaco documentation source)

---

## 🙏 Acknowledgments

- **Dataset Source**: Silvaco TCAD user manuals and documentation
- **Course**: CSC 375/575 - Generative AI, Quinnipiac University
- **Instructor**: Prof. Rongyu Lin
- **Frameworks**: Hugging Face Transformers, PyTorch, PEFT (LoRA)

---

## 📧 Contact

**Blessings Sindiso Mailos**
- GitHub: [@Mailos07](https://github.com/Mailos07)
- Email: blessmailos@gmail.com
- LinkedIn: [Your LinkedIn]

---

## 🔗 Related Work

- [Hugging Face Transformers](https://huggingface.co/transformers/)
- [PEFT: Parameter-Efficient Fine-Tuning](https://github.com/huggingface/peft)
- [Silvaco TCAD Documentation](https://www.silvaco.com/)
- [SPICE Circuit Simulator](https://en.wikipedia.org/wiki/SPICE)

---

**Built with ❤️ using Transformers and LoRA**
