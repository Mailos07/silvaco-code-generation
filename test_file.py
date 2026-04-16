# test_file.py
import json

try:
    with open('silvaco_dataset_train.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
    print(f"✓ File loaded successfully!")
    print(f"✓ Number of samples: {len(data)}")
    print(f"✓ First sample keys: {data[0].keys()}")
except FileNotFoundError:
    print("✗ File not found")
except json.JSONDecodeError as e:
    print(f"✗ JSON decode error: {e}")
except Exception as e:
    print(f"✗ Error: {e}")