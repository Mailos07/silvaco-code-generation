# evaluation_metrics.py
import re

class SilvacoCodeEvaluator:
    """Comprehensive evaluation metrics for Silvaco code"""
    
    def __init__(self):
        self.required_components = ['.END', '.PARAM', '.SUBCKT', 'M0']
        
    def evaluate_syntax_correctness(self, generated_code):
        """Metric 1: Syntax validation (0-100 score)"""
        score = 0
        checks = {
            'has_end_statement': r'\.END\s*$',
            'valid_component_format': r'^[RCLMVIX]\w+\s+\d+\s+\d+',
            'valid_subcircuit': r'\.SUBCKT.*\.ENDS',
            'no_syntax_errors': r'^[^#]',  # No Python-style comments
            'proper_node_numbering': r'\b\d+\b'
        }
        
        for check, pattern in checks.items():
            if re.search(pattern, generated_code, re.MULTILINE):
                score += 20
                
        return min(score, 100)
    
    def evaluate_semantic_accuracy(self, generated_code, expected_features):
        """Metric 2: Check if code implements required features"""
        score = 0
        total_features = len(expected_features)
        
        for feature in expected_features:
            if feature.lower() in generated_code.lower():
                score += 1
                
        return (score / total_features) * 100 if total_features > 0 else 0
    
    def evaluate_completeness(self, generated_code):
        """Metric 3: Check for essential SPICE elements"""
        required_elements = [
            (r'\.SUBCKT', 'Subcircuit definition'),
            (r'\.PARAM', 'Parameter definitions'),
            (r'M\d+', 'MOSFET components'),
            (r'\.(AC|TRAN|HARMONIC|OP)', 'Analysis command'),
            (r'\.END', 'End statement'),
            (r'\.inc', 'Model file inclusion')
        ]
        
        found = 0
        for pattern, description in required_elements:
            if re.search(pattern, generated_code, re.IGNORECASE):
                found += 1
                
        return (found / len(required_elements)) * 100
    
    def evaluate_code_quality(self, generated_code):
        """Metric 4: Code quality assessment"""
        quality_score = 0
        
        # Check formatting
        if '\n' in generated_code and len(generated_code.split('\n')) > 10:
            quality_score += 25  # Multi-line formatting
            
        # Check for comments
        if '*' in generated_code:
            quality_score += 25
            
        # Check for meaningful naming (not just numbers)
        if re.search(r'[A-Za-z_]+\d+', generated_code):
            quality_score += 25
            
        # Check for proper indentation (spaces before continuation lines)
        if re.search(r'^\+', generated_code, re.MULTILINE):
            quality_score += 25
            
        return quality_score
    
    def comprehensive_evaluation(self, generated_code, test_case):
        """Run all metrics"""
        results = {
            'test_id': test_case['id'],
            'syntax_score': self.evaluate_syntax_correctness(generated_code),
            'semantic_score': self.evaluate_semantic_accuracy(
                generated_code, 
                test_case['expected_features']
            ),
            'completeness_score': self.evaluate_completeness(generated_code),
            'quality_score': self.evaluate_code_quality(generated_code)
        }
        
        # Weighted average
        results['overall_score'] = (
            0.25 * results['syntax_score'] +
            0.40 * results['semantic_score'] +
            0.20 * results['completeness_score'] +
            0.15 * results['quality_score']
        )
        
        return results