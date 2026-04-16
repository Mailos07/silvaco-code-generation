# benchmark_design.py
import json

# Design at least 20 diverse test cases
test_cases = [
    {
        "id": "test_001",
        "category": "VCO_simple",
        "difficulty": "easy",
        "instruction": "Design a simple voltage-controlled oscillator using a ring oscillator topology with 3 inverter stages. The VCO should operate at 1GHz center frequency with a tuning voltage range of 0-1.8V. Include harmonic balance analysis to determine phase noise at 1MHz offset.",
        "expected_features": ["MOSFET inverters", "harmonic balance", "phase noise analysis"],
        "complexity_score": 3
    },
    {
        "id": "test_002",
        "category": "LNA_advanced",
        "difficulty": "hard",
        "instruction": "Create a two-stage cascode low-noise amplifier for 5GHz operation. The first stage should use source degeneration for input matching. Include S-parameter analysis from 1-10GHz, stability analysis, and IIP3 characterization using two-tone test at 5.0GHz and 5.01GHz.",
        "expected_features": ["cascode", "two-stage", "S-parameters", "IIP3", "two-tone"],
        "complexity_score": 8
    },
    {
        "id": "test_003",
        "category": "edge_case",
        "difficulty": "medium",
        "instruction": "Design a differential pair amplifier with active load operating from a 1.2V supply. The circuit must handle common-mode input range of 0.3-0.9V. Perform DC sweep analysis and small-signal AC analysis.",
        "expected_features": ["differential pair", "active load", "DC sweep", "AC analysis"],
        "complexity_score": 5
    },
    # Add 17 more test cases covering:
    # - Mixers (Gilbert cell, passive)
    # - Filters (active, switched-capacitor)
    # - Power amplifiers
    # - Op-amps
    # - Edge cases (unusual constraints, multi-objective)
]

# Save test cases
with open('benchmark_test_cases.json', 'w') as f:
    json.dump(test_cases, f, indent=2)

print(f"Created {len(test_cases)} test cases")