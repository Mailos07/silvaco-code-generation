# 🚀 GitHub Setup Instructions

## Step-by-Step Guide to Push Your Project to GitHub

### Prerequisites
- ✅ GitHub account (username: Mailos07)
- ✅ Git installed on your computer
- ✅ Project files ready

---

## STEP 1: Create Repository on GitHub

1. **Go to GitHub**: https://github.com
2. **Click** the "+" icon (top right) → "New repository"
3. **Fill in details:**
   - Repository name: `silvaco-code-generation`
   - Description: `Fine-tuning transformer models for Silvaco SPICE code generation using LoRA`
   - Visibility: ✅ **Public** (required for Hugging Face application!)
   - ❌ DO NOT initialize with README (we have one)
4. **Click** "Create repository"

---

## STEP 2: Prepare Your Local Project

### Open Terminal/Command Prompt and navigate to your project folder:

```bash
# Windows (replace with your actual path):
cd C:\Users\mailo\OneDrive\Desktop\fall25\GEN AI\final_project_data\data

# Mac/Linux:
cd /path/to/your/project/data
```

---

## STEP 3: Initialize Git Repository

Run these commands **ONE BY ONE**:

```bash
# 1. Initialize git
git init

# 2. Add all files
git add .

# 3. Make first commit
git commit -m "Initial commit: Silvaco SPICE code generation with transformers"

# 4. Rename branch to main
git branch -M main

# 5. Add GitHub repository as remote
git remote add origin https://github.com/Mailos07/silvaco-code-generation.git

# 6. Push to GitHub
git push -u origin main
```

---

## STEP 4: What to Upload (and NOT Upload)

### ✅ DO UPLOAD:
- `src/` folder (all Python scripts)
- `notebooks/` (Jupyter notebook)
- `benchmarks/` (benchmark files)
- `docs/` (technical report)
- `README.md`
- `requirements.txt`
- `.gitignore`
- `LICENSE`

### ❌ DO NOT UPLOAD (already in .gitignore):
- `silvaco-model/` (too large - 100MB+ each checkpoint)
- `silvaco-model-final/` (too large)
- `silvaco_dataset_train.json` (6.2MB - might be too large)
- `Silvaco_Examples_Student.zip` (18MB)
- Any `.bin` or `.safetensors` model files

---

## STEP 5: Handling Large Files (Model Checkpoints)

Since model files are too large for GitHub, you have **two options**:

### Option A: Upload Model to Hugging Face Hub (RECOMMENDED)

```python
# Install huggingface-hub
pip install huggingface-hub

# Upload model (run this in Python)
from huggingface_hub import HfApi

api = HfApi()
api.upload_folder(
    folder_path="./silvaco-model-final",
    repo_id="Mailos07/silvaco-spice-generator",
    repo_type="model"
)
```

Then add to README:
```markdown
## Download Trained Model
https://huggingface.co/Mailos07/silvaco-spice-generator
```

### Option B: Use Git LFS (Large File Storage)

```bash
# Install Git LFS
git lfs install

# Track large files
git lfs track "*.bin"
git lfs track "*.safetensors"

# Add and commit
git add .gitattributes
git commit -m "Add Git LFS tracking"
```

---

## STEP 6: Verify Upload

1. Go to: https://github.com/Mailos07/silvaco-code-generation
2. You should see:
   - ✅ README displayed on homepage
   - ✅ All folders visible
   - ✅ Green "Public" badge
   - ✅ MIT License badge

---

## STEP 7: Update README with Live Links

Edit README.md and update:

```markdown
## 🔗 Links

- **GitHub Repository**: https://github.com/Mailos07/silvaco-code-generation
- **Trained Model**: [Coming soon - will upload to Hugging Face]
- **Demo Notebook**: [notebooks/Silvaco_Training_Colab.ipynb](notebooks/Silvaco_Training_Colab.ipynb)
```

Commit changes:
```bash
git add README.md
git commit -m "Update links"
git push
```

---

## TROUBLESHOOTING

### Error: "large files detected"
**Solution**: Files over 100MB can't be pushed. Use Git LFS or upload to Hugging Face.

### Error: "remote: Permission denied"
**Solution**: Set up authentication:
```bash
git config --global user.name "Mailos07"
git config --global user.email "blessmailos@gmail.com"
```

### Error: "failed to push some refs"
**Solution**: Pull first, then push:
```bash
git pull origin main --allow-unrelated-histories
git push origin main
```

### Can't find project folder
**Solution**: Look at your first screenshot - the path is:
```
C:\Users\mailo\OneDrive\Desktop\fall25\GEN AI\final_project_data\data
```

---

## STEP 8: For Hugging Face Application

Once on GitHub, you can answer their question:

```
Question: "Please detail what you have built on top of transformers over 
          the last 3 years. Public link required."

Your Answer:
"I built a Silvaco SPICE code generation system using transformer models 
fine-tuned with LoRA. The system takes natural language circuit design 
descriptions and generates complete, syntactically correct SPICE netlists 
for semiconductor simulation.

GitHub: https://github.com/Mailos07/silvaco-code-generation

Technical Stack:
- Base Model: Qwen2.5-0.5B (500M parameters)
- Fine-tuning: LoRA (r=16, alpha=32) - 99% parameter reduction
- Framework: Hugging Face Transformers + PEFT
- Training: 713 circuit design samples
- Evaluation: Custom metrics for syntax, semantics, completeness

Key Achievement: Successfully generated SPICE code for VCOs, LNAs, mixers, 
and amplifiers with comprehensive evaluation framework measuring syntax 
correctness, semantic accuracy, and code quality.

Built as part of graduate coursework in Generative AI (Fall 2025)."
```

---

## QUICK REFERENCE COMMANDS

```bash
# Check status
git status

# Add specific file
git add filename.py

# Commit changes
git commit -m "Description of changes"

# Push to GitHub
git push origin main

# Pull latest changes
git pull origin main

# View commit history
git log --oneline
```

---

## NEED HELP?

If you get stuck, send me:
1. The exact error message
2. Which step you're on
3. Screenshot of your terminal

I'll help you debug!

---

**YOU'RE READY TO PUSH! 🚀**

Start with STEP 1 and work through each step carefully.
