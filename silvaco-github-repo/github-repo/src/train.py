import json
from transformers import (
    AutoModelForCausalLM, 
    AutoTokenizer, 
    TrainingArguments, 
    Trainer
)
from datasets import Dataset
from peft import LoraConfig, get_peft_model, TaskType

MODEL_NAME = "Qwen/Qwen2.5-0.5B"  # or "gpt2-medium", "TinyLlama/TinyLlama-1.1B-intermediate-step-1431k-3T"

print(f"Loading model and tokenizer: {MODEL_NAME}")

# Load tokenizer
tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

# Set padding token if not exists
if tokenizer.pad_token is None:
    tokenizer.pad_token = tokenizer.eos_token

# Load model
model = AutoModelForCausalLM.from_pretrained(
    MODEL_NAME,
    device_map="auto",
    torch_dtype="auto"
)

# Update model config
model.config.pad_token_id = tokenizer.pad_token_id

print(f"Model parameters: {model.num_parameters() / 1e6:.1f}M")

lora_config = LoraConfig(
    task_type=TaskType.CAUSAL_LM,
    r=16,
    lora_alpha=32,
    lora_dropout=0.05,
    target_modules=["q_proj", "v_proj"],  # Adjust based on model
    bias="none"
)

model = get_peft_model(model, lora_config)
trainable_params = sum(p.numel() for p in model.parameters() if p.requires_grad)
print(f"Trainable parameters: {trainable_params / 1e6:.2f}M")


def format_prompt(instruction, output=None):
    """Format instruction-output pair"""
    if output:
        return f"""### Instruction:
{instruction}

### Response:
{output}"""
    else:
        return f"""### Instruction:
{instruction}

### Response:
"""

def preprocess_function(examples):
    """Tokenize the dataset - tokenizer is now defined globally"""
    texts = [format_prompt(inst, out) 
             for inst, out in zip(examples['instruction'], examples['output'])]
    
    tokenized = tokenizer(
        texts,
        truncation=True,
        max_length=2048,
        padding='max_length',
        return_tensors='pt'
    )
    
    tokenized['labels'] = tokenized['input_ids'].clone()
    return tokenized

print("\nLoading training data...")

# Load the split datasets
with open('train_split.json', 'r') as f:
    train_data = json.load(f)

with open('val_split.json', 'r') as f:
    val_data = json.load(f)

print(f"Training samples: {len(train_data)}")
print(f"Validation samples: {len(val_data)}")

# Convert to Hugging Face Dataset format
train_dataset = Dataset.from_dict({
    'instruction': [d['instruction'] for d in train_data],
    'output': [d['output'] for d in train_data]
})

val_dataset = Dataset.from_dict({
    'instruction': [d['instruction'] for d in val_data],
    'output': [d['output'] for d in val_data]
})


print("\nTokenizing datasets...")

tokenized_train = train_dataset.map(
    preprocess_function,
    batched=True,
    remove_columns=train_dataset.column_names,
    desc="Tokenizing training data"
)

tokenized_val = val_dataset.map(
    preprocess_function,
    batched=True,
    remove_columns=val_dataset.column_names,
    desc="Tokenizing validation data"
)

print(f"Tokenized training samples: {len(tokenized_train)}")
print(f"Tokenized validation samples: {len(tokenized_val)}")


training_args = TrainingArguments(
    output_dir="./silvaco-model",
    num_train_epochs=3,
    per_device_train_batch_size=2,
    per_device_eval_batch_size=2,
    gradient_accumulation_steps=4,
    learning_rate=5e-5,
    warmup_steps=100,
    logging_steps=50,
    eval_strategy="steps",
    eval_steps=250,
    save_steps=250,   # evaluate and save at the same time.
    save_total_limit=3,
    fp16=True,  # Use mixed precision (set to False if you have issues)
    report_to="none",
    load_best_model_at_end=True,
    metric_for_best_model="eval_loss",
)


trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=tokenized_train,
    eval_dataset=tokenized_val,
)

# Start training
print("\nStarting training...")
trainer.train() 

print("\nSaving final model...")
trainer.save_model("./silvaco-model-final")
tokenizer.save_pretrained("./silvaco-model-final")
print("Training complete!")

print("\n" + "=" * 60)
print("Model saved to: ./silvaco-model-final")
print("=" * 60)