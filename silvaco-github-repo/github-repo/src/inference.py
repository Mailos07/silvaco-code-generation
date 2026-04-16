#!/usr/bin/env python3
"""
Inference script for Silvaco SPICE code generation.
Usage: python inference.py --instruction "Your circuit description"
"""

import argparse
from transformers import AutoModelForCausalLM, AutoTokenizer
import torch

def load_model(model_path="./silvaco-model-final"):
    """Load the fine-tuned model and tokenizer"""
    print(f"Loading model from {model_path}...")
    
    tokenizer = AutoTokenizer.from_pretrained(model_path)
    model = AutoModelForCausalLM.from_pretrained(
        model_path,
        device_map="auto",
        torch_dtype=torch.float16
    )
    
    print("✓ Model loaded successfully!")
    return model, tokenizer

def format_prompt(instruction):
    """Format instruction as prompt"""
    return f"""### Instruction:
{instruction}

### Response:
"""

def generate_code(model, tokenizer, instruction, max_new_tokens=1024, 
                 temperature=0.7, top_p=0.9):
    """Generate Silvaco code from instruction"""
    
    prompt = format_prompt(instruction)
    
    inputs = tokenizer(prompt, return_tensors="pt").to(model.device)
    
    print("\nGenerating code...")
    with torch.no_grad():
        outputs = model.generate(
            **inputs,
            max_new_tokens=max_new_tokens,
            temperature=temperature,
            top_p=top_p,
            do_sample=True,
            pad_token_id=tokenizer.pad_token_id,
            eos_token_id=tokenizer.eos_token_id,
        )
    
    generated_text = tokenizer.decode(outputs[0], skip_special_tokens=True)
    
    # Extract only the response part
    if "### Response:" in generated_text:
        code = generated_text.split("### Response:")[1].strip()
    else:
        code = generated_text
    
    return code

def main():
    parser = argparse.ArgumentParser(description="Generate Silvaco SPICE code from natural language")
    parser.add_argument("--instruction", type=str, required=True,
                       help="Circuit design specification")
    parser.add_argument("--model_path", type=str, default="./silvaco-model-final",
                       help="Path to fine-tuned model")
    parser.add_argument("--max_tokens", type=int, default=1024,
                       help="Maximum tokens to generate")
    parser.add_argument("--temperature", type=float, default=0.7,
                       help="Sampling temperature")
    parser.add_argument("--top_p", type=float, default=0.9,
                       help="Nucleus sampling threshold")
    parser.add_argument("--output", type=str, default=None,
                       help="Output file path (optional)")
    
    args = parser.parse_args()
    
    # Load model
    model, tokenizer = load_model(args.model_path)
    
    # Generate code
    generated_code = generate_code(
        model, 
        tokenizer, 
        args.instruction,
        max_new_tokens=args.max_tokens,
        temperature=args.temperature,
        top_p=args.top_p
    )
    
    # Display results
    print("\n" + "=" * 60)
    print("GENERATED SILVACO CODE:")
    print("=" * 60)
    print(generated_code)
    print("=" * 60)
    
    # Save to file if specified
    if args.output:
        with open(args.output, 'w') as f:
            f.write(generated_code)
        print(f"\n✓ Code saved to {args.output}")

if __name__ == "__main__":
    main()
