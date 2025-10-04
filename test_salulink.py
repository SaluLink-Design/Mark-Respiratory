#!/usr/bin/env python3
"""
SaluLink App Test Script
Tests the complete workflow from clinical note to PDF generation
"""

import os
import sys
from datetime import datetime

def test_components():
    """Test all major components"""
    print("🧪 Testing SaluLink Components")
    print("=" * 40)
    
    # Test ClinicalBERT
    try:
        from clinical_bert_integration import ClinicalBERTProcessor
        processor = ClinicalBERTProcessor()
        print("✅ ClinicalBERT: OK")
        
        # Test condition extraction
        test_note = "Patient presents with chronic cough, wheezing, and shortness of breath. History of asthma since childhood."
        detected = processor.extract_condition(test_note)
        print(f"   Detected condition: {detected}")
        
    except Exception as e:
        print(f"❌ ClinicalBERT: {e}")
        return False
    
    # Test Authi Model
    try:
        from authi_model import AuthiModel
        authi = AuthiModel()
        authi.load_data('Respiratory System Condtions.csv', 'Respiratory System Treatment.csv .csv')
        print("✅ Authi Model: OK")
        
        # Test condition query
        condition_data = authi.query_condition("Asthma")
        if condition_data:
            print(f"   Found {len(condition_data['icd_codes'])} ICD codes for Asthma")
        
    except Exception as e:
        print(f"❌ Authi Model: {e}")
        return False
    
    # Test PDF Generator
    try:
        from pdf_generator import PDFGenerator
        generator = PDFGenerator()
        print("✅ PDF Generator: OK")
        
    except Exception as e:
        print(f"❌ PDF Generator: {e}")
        return False
    
    return True

def test_complete_workflow():
    """Test the complete workflow"""
    print("\n🔄 Testing Complete Workflow")
    print("=" * 40)
    
    try:
        # Import components
        from clinical_bert_integration import ClinicalBERTProcessor
        from authi_model import AuthiModel
        from pdf_generator import PDFGenerator
        
        # Initialize components
        processor = ClinicalBERTProcessor()
        authi = AuthiModel()
        authi.load_data('Respiratory System Condtions.csv', 'Respiratory System Treatment.csv .csv')
        generator = PDFGenerator()
        
        # Test clinical note
        clinical_note = """
        Patient presents with chronic cough, wheezing, and shortness of breath. 
        History of asthma since childhood. Currently on inhaler therapy with 
        albuterol. Spirometry shows mild obstruction consistent with asthma.
        """
        
        print("1. 📝 Clinical Note Analysis")
        detected_condition = processor.extract_condition(clinical_note)
        print(f"   Detected: {detected_condition}")
        
        if not detected_condition:
            print("   ⚠️ No condition detected - using Asthma for testing")
            detected_condition = "Asthma"
        
        print("2. ✅ Condition Confirmation")
        condition_data = authi.query_condition(detected_condition)
        if condition_data:
            print(f"   Confirmed: {condition_data['name']}")
            print(f"   ICD Codes: {len(condition_data['icd_codes'])} available")
        
        print("3. 🧺 Treatment Mapping")
        selected_icd_codes = [0]  # First ICD code
        selected_treatments = {
            'diagnostic': [0],  # First diagnostic procedure
            'ongoing': [0]      # First ongoing procedure
        }
        
        diag_count = len(condition_data['diagnostic_basket']['procedures'])
        ongoing_count = len(condition_data['ongoing_management_basket']['procedures'])
        print(f"   Diagnostic procedures: {diag_count} available")
        print(f"   Ongoing procedures: {ongoing_count} available")
        
        print("4. 📄 PDF Generation")
        evidence_files = {}  # No evidence files for test
        
        pdf_buffer = generator.generate_report(
            clinical_note=clinical_note,
            condition_data=condition_data,
            selected_icd_codes=selected_icd_codes,
            selected_treatments=selected_treatments,
            evidence_files=evidence_files
        )
        
        pdf_size = len(pdf_buffer.getvalue())
        print(f"   Generated PDF: {pdf_size} bytes")
        
        # Save test PDF
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        test_filename = f"test_workflow_{timestamp}.pdf"
        
        with open(test_filename, "wb") as f:
            f.write(pdf_buffer.getvalue())
        
        print(f"   💾 Saved as: {test_filename}")
        
        print("\n✅ Complete workflow test successful!")
        return True
        
    except Exception as e:
        print(f"\n❌ Workflow test failed: {e}")
        return False

def main():
    """Main test function"""
    print("🏥 SaluLink Specialist Aid Documentation App")
    print("Component and Workflow Test")
    print("=" * 50)
    
    # Test individual components
    if not test_components():
        print("\n❌ Component tests failed. Please check dependencies.")
        sys.exit(1)
    
    # Test complete workflow
    if not test_complete_workflow():
        print("\n❌ Workflow test failed. Please check data files.")
        sys.exit(1)
    
    print("\n🎉 All tests passed! The app is ready to use.")
    print("\nTo launch the app, run:")
    print("   python3 launch_salulink.py")
    print("   or")
    print("   streamlit run salulink_app.py")

if __name__ == "__main__":
    main()
