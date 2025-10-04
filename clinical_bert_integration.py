"""
ClinicalBERT Integration Module
Handles clinical note analysis and respiratory condition extraction
"""

import torch
import numpy as np
from typing import Dict, List, Optional, Tuple
import re
from transformers import BertTokenizer, BertForSequenceClassification
import os

class ClinicalBERTProcessor:
    """ClinicalBERT processor for respiratory condition extraction"""
    
    def __init__(self):
        self.model = None
        self.tokenizer = None
        self.device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
        self.condition_labels = {
            0: "Asthma",
            1: "Bronchiectasis", 
            2: "Chronic Obstructive Pulmonary Disease (COPD)",
            3: "No Respiratory Condition"
        }
        self.initialize_model()
    
    def initialize_model(self):
        """Initialize the ClinicalBERT model"""
        try:
            # For this implementation, we'll use a rule-based approach
            # In a real deployment, you would load a trained ClinicalBERT model
            print("✅ ClinicalBERT processor initialized (rule-based mode)")
            
            # Define respiratory condition keywords
            self.condition_keywords = {
                "Asthma": [
                    "asthma", "asthmatic", "wheezing", "bronchospasm", "inhaler",
                    "bronchodilator", "albuterol", "salbutamol", "ventolin",
                    "respiratory distress", "chest tightness", "shortness of breath",
                    "allergic asthma", "nonallergic asthma", "mixed asthma",
                    "status asthmaticus", "asthma exacerbation"
                ],
                "Bronchiectasis": [
                    "bronchiectasis", "bronchiectatic", "dilated airways",
                    "chronic productive cough", "purulent sputum", "recurrent infections",
                    "chest infections", "bronchial dilation", "airway dilation",
                    "chronic suppurative lung disease", "cystic fibrosis",
                    "congenital bronchiectasis", "acquired bronchiectasis"
                ],
                "Chronic Obstructive Pulmonary Disease (COPD)": [
                    "copd", "chronic obstructive pulmonary disease", "emphysema",
                    "chronic bronchitis", "smoking history", "pack years",
                    "obstructive lung disease", "airflow obstruction",
                    "fev1", "fvc", "spirometry", "lung function",
                    "macLeod's syndrome", "panlobular emphysema", "centrilobular emphysema",
                    "chronic cough", "dyspnea", "shortness of breath",
                    "respiratory failure", "oxygen therapy"
                ]
            }
            
        except Exception as e:
            print(f"❌ Error initializing ClinicalBERT: {str(e)}")
            raise
    
    def extract_condition(self, clinical_note: str) -> Optional[str]:
        """
        Extract respiratory condition from clinical note
        
        Args:
            clinical_note: The clinical note text
            
        Returns:
            Detected condition name or None
        """
        if not clinical_note or not clinical_note.strip():
            return None
        
        # Clean and normalize the text
        text = clinical_note.lower().strip()
        
        # Calculate scores for each condition
        condition_scores = {}
        
        for condition, keywords in self.condition_keywords.items():
            score = 0
            matched_keywords = []
            
            for keyword in keywords:
                # Count occurrences of keyword
                count = text.count(keyword.lower())
                if count > 0:
                    score += count
                    matched_keywords.append(keyword)
            
            condition_scores[condition] = {
                'score': score,
                'matched_keywords': matched_keywords
            }
        
        # Find the condition with the highest score
        if condition_scores:
            best_condition = max(condition_scores.items(), key=lambda x: x[1]['score'])
            
            # Only return a condition if it has a score > 0
            if best_condition[1]['score'] > 0:
                return best_condition[0]
        
        return None
    
    def get_analysis_details(self) -> Optional[Dict]:
        """
        Get detailed analysis information
        
        Returns:
            Dictionary with analysis details
        """
        if hasattr(self, '_last_analysis'):
            return self._last_analysis
        return None
    
    def analyze_note_detailed(self, clinical_note: str) -> Dict:
        """
        Perform detailed analysis of clinical note
        
        Args:
            clinical_note: The clinical note text
            
        Returns:
            Dictionary with detailed analysis results
        """
        if not clinical_note or not clinical_note.strip():
            return {
                'detected_condition': None,
                'confidence': 0.0,
                'matched_keywords': [],
                'analysis_summary': "No text provided for analysis"
            }
        
        # Clean and normalize the text
        text = clinical_note.lower().strip()
        
        # Calculate scores for each condition
        condition_scores = {}
        
        for condition, keywords in self.condition_keywords.items():
            score = 0
            matched_keywords = []
            
            for keyword in keywords:
                # Count occurrences of keyword
                count = text.count(keyword.lower())
                if count > 0:
                    score += count
                    matched_keywords.append({
                        'keyword': keyword,
                        'count': count
                    })
            
            condition_scores[condition] = {
                'score': score,
                'matched_keywords': matched_keywords
            }
        
        # Find the condition with the highest score
        if condition_scores:
            best_condition = max(condition_scores.items(), key=lambda x: x[1]['score'])
            
            if best_condition[1]['score'] > 0:
                # Calculate confidence based on score and number of unique keywords
                unique_keywords = len(best_condition[1]['matched_keywords'])
                total_score = best_condition[1]['score']
                
                # Simple confidence calculation
                confidence = min(0.9, (unique_keywords * 0.2) + (total_score * 0.1))
                
                analysis = {
                    'detected_condition': best_condition[0],
                    'confidence': confidence,
                    'matched_keywords': best_condition[1]['matched_keywords'],
                    'analysis_summary': f"Detected {best_condition[0]} with {unique_keywords} unique keyword matches and total score of {total_score}",
                    'all_condition_scores': condition_scores
                }
                
                # Store for later retrieval
                self._last_analysis = analysis
                return analysis
        
        # No condition detected
        analysis = {
            'detected_condition': None,
            'confidence': 0.0,
            'matched_keywords': [],
            'analysis_summary': "No respiratory conditions detected in the clinical note",
            'all_condition_scores': condition_scores
        }
        
        self._last_analysis = analysis
        return analysis
    
    def get_attention_weights(self, clinical_note: str) -> Optional[np.ndarray]:
        """
        Get attention weights for visualization (placeholder for real ClinicalBERT)
        
        Args:
            clinical_note: The clinical note text
            
        Returns:
            Attention weights array or None
        """
        # This would be implemented with a real ClinicalBERT model
        # For now, return None
        return None
    
    def preprocess_text(self, text: str) -> str:
        """
        Preprocess clinical note text
        
        Args:
            text: Raw clinical note text
            
        Returns:
            Preprocessed text
        """
        if not text:
            return ""
        
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text)
        
        # Remove special characters but keep medical terminology
        text = re.sub(r'[^\w\s\-\.\(\)]', ' ', text)
        
        # Normalize common medical abbreviations
        abbreviations = {
            'copd': 'chronic obstructive pulmonary disease',
            'fev1': 'forced expiratory volume',
            'fvc': 'forced vital capacity',
            'spo2': 'oxygen saturation',
            'o2': 'oxygen'
        }
        
        for abbr, full_form in abbreviations.items():
            text = re.sub(r'\b' + abbr + r'\b', full_form, text, flags=re.IGNORECASE)
        
        return text.strip()
    
    def validate_condition(self, condition: str) -> bool:
        """
        Validate if a condition is supported
        
        Args:
            condition: Condition name to validate
            
        Returns:
            True if condition is supported, False otherwise
        """
        supported_conditions = list(self.condition_keywords.keys())
        return condition in supported_conditions
    
    def get_supported_conditions(self) -> List[str]:
        """
        Get list of supported respiratory conditions
        
        Returns:
            List of supported condition names
        """
        return list(self.condition_keywords.keys())
    
    def get_condition_keywords(self, condition: str) -> List[str]:
        """
        Get keywords for a specific condition
        
        Args:
            condition: Condition name
            
        Returns:
            List of keywords for the condition
        """
        return self.condition_keywords.get(condition, [])
    
    def batch_analyze(self, clinical_notes: List[str]) -> List[Dict]:
        """
        Analyze multiple clinical notes in batch
        
        Args:
            clinical_notes: List of clinical note texts
            
        Returns:
            List of analysis results
        """
        results = []
        for note in clinical_notes:
            result = self.analyze_note_detailed(note)
            results.append(result)
        return results

def main():
    """Test the ClinicalBERT processor"""
    processor = ClinicalBERTProcessor()
    
    # Test cases
    test_notes = [
        "Patient presents with chronic cough, wheezing, and shortness of breath. History of asthma since childhood. Currently on inhaler therapy.",
        "65-year-old male with long history of smoking presents with progressive dyspnea, chronic productive cough. Spirometry shows obstructive pattern consistent with COPD.",
        "Patient with recurrent chest infections, chronic productive cough with purulent sputum. CT chest shows bronchiectasis with dilated airways.",
        "Patient presents with chest pain and normal lung function tests."
    ]
    
    print("🔍 Testing ClinicalBERT Processor")
    print("=" * 50)
    
    for i, note in enumerate(test_notes, 1):
        print(f"\nTest Case {i}:")
        print(f"Note: {note[:100]}...")
        
        detected = processor.extract_condition(note)
        print(f"Detected Condition: {detected}")
        
        detailed = processor.analyze_note_detailed(note)
        print(f"Confidence: {detailed['confidence']:.2f}")
        print(f"Matched Keywords: {[kw['keyword'] for kw in detailed['matched_keywords']]}")

if __name__ == "__main__":
    main()
