"""
SaluLink Specialist Aid Documentation App
Respiratory System Conditions - PMB Compliance Tool

This app assists medical specialists in documenting respiratory system cases
for Prescribed Minimum Benefit (PMB) compliance using ClinicalBERT and Authi 1.0.
"""

import streamlit as st
import pandas as pd
import numpy as np
import json
import os
from datetime import datetime
from typing import Dict, List, Optional, Tuple
import base64
from io import BytesIO

# Import our custom modules
from authi_model import AuthiModel
from clinical_bert_integration import ClinicalBERTProcessor
from pdf_generator import PDFGenerator
from file_utils import cached_path

# Page configuration
st.set_page_config(
    page_title="SaluLink Specialist Aid",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1C1C1C;
        text-align: center;
        margin-bottom: 2rem;
    }
    
    .section-header {
        font-size: 1.5rem;
        font-weight: 600;
        color: #1C1C1C;
        margin-top: 2rem;
        margin-bottom: 1rem;
        border-bottom: 2px solid #38B6FF;
        padding-bottom: 0.5rem;
    }
    
    .info-box {
        background-color: #F7F9FB;
        padding: 1rem;
        border-radius: 10px;
        border-left: 4px solid #38B6FF;
        margin: 1rem 0;
    }
    
    .success-box {
        background-color: #E8F5E8;
        padding: 1rem;
        border-radius: 10px;
        border-left: 4px solid #4CAF50;
        margin: 1rem 0;
    }
    
    .warning-box {
        background-color: #FFF3E0;
        padding: 1rem;
        border-radius: 10px;
        border-left: 4px solid #FF9800;
        margin: 1rem 0;
    }
    
    .condition-card {
        background-color: #FFFFFF;
        padding: 1.5rem;
        border-radius: 15px;
        box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        margin: 1rem 0;
        border: 1px solid #E0E0E0;
    }
    
    .treatment-item {
        background-color: #F8F9FA;
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
        border-left: 3px solid #38B6FF;
    }
    
    .sidebar .sidebar-content {
        background: linear-gradient(180deg, rgba(178, 176, 176, 1) 0%, rgba(76, 75, 75, 1) 100%);
    }
</style>
""", unsafe_allow_html=True)

class SaluLinkApp:
    """Main SaluLink application class"""
    
    def __init__(self):
        self.authi_model = None
        self.clinical_bert = None
        self.pdf_generator = None
        self.initialize_models()
    
    def initialize_models(self):
        """Initialize the AI models"""
        try:
            # Initialize Authi 1.0
            self.authi_model = AuthiModel()
            conditions_file = "Respiratory System Condtions.csv"
            treatment_file = "Respiratory System Treatment.csv .csv"
            
            if os.path.exists(conditions_file) and os.path.exists(treatment_file):
                self.authi_model.load_data(conditions_file, treatment_file)
                st.success("✅ Authi 1.0 initialized successfully!")
            else:
                st.error("❌ Required CSV files not found. Please ensure both CSV files are in the project directory.")
                return
            
            # Initialize ClinicalBERT
            self.clinical_bert = ClinicalBERTProcessor()
            st.success("✅ ClinicalBERT initialized successfully!")
            
            # Initialize PDF Generator
            self.pdf_generator = PDFGenerator()
            st.success("✅ PDF Generator initialized successfully!")
            
        except Exception as e:
            st.error(f"❌ Error initializing models: {str(e)}")
    
    def render_sidebar(self):
        """Render the sidebar navigation"""
        st.sidebar.markdown("## 🏥 SaluLink")
        st.sidebar.markdown("### Specialist Aid Documentation")
        
        # Navigation
        page = st.sidebar.selectbox(
            "Navigate",
            ["🏠 Home", "📝 New Case", "📊 Analytics", "⚙️ Settings"]
        )
        
        st.sidebar.markdown("---")
        
        # Quick actions
        st.sidebar.markdown("### Quick Actions")
        if st.sidebar.button("🆕 New Conversation", use_container_width=True):
            st.session_state.clear()
            st.rerun()
        
        if st.sidebar.button("🗑️ Clear All Data", use_container_width=True):
            st.session_state.clear()
            st.rerun()
        
        st.sidebar.markdown("---")
        
        # App info
        st.sidebar.markdown("### App Information")
        st.sidebar.markdown("**Version:** 1.0.0")
        st.sidebar.markdown("**Purpose:** PMB Compliance for Respiratory Conditions")
        st.sidebar.markdown("**Supported Conditions:**")
        st.sidebar.markdown("- Asthma")
        st.sidebar.markdown("- Bronchiectasis") 
        st.sidebar.markdown("- COPD")
        
        st.sidebar.markdown("---")
        
        # Disclaimer
        st.sidebar.markdown("""
        <div class="info-box">
        <strong>⚠️ Important:</strong><br>
        This app does not submit requests to medical aids. 
        It assists in documentation for PMB compliance only.
        </div>
        """, unsafe_allow_html=True)
        
        return page
    
    def render_home_page(self):
        """Render the home page"""
        st.markdown('<div class="main-header">🏥 SaluLink Specialist Aid Documentation App</div>', unsafe_allow_html=True)
        
        st.markdown("""
        <div class="info-box">
        <h3>Welcome to SaluLink</h3>
        <p>Your comprehensive tool for documenting respiratory system cases for Prescribed Minimum Benefit (PMB) compliance.</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Features overview
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("""
            <div class="condition-card">
            <h4>🔍 AI-Powered Analysis</h4>
            <p>ClinicalBERT extracts respiratory conditions from clinical notes with high accuracy.</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown("""
            <div class="condition-card">
            <h4>📋 PMB Compliance</h4>
            <p>Authi 1.0 maps conditions to ICD-10 codes and PMB treatment baskets.</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown("""
            <div class="condition-card">
            <h4>📄 Documentation</h4>
            <p>Generate comprehensive PDF reports for medical scheme claims.</p>
            </div>
            """, unsafe_allow_html=True)
        
        # Workflow diagram
        st.markdown('<div class="section-header">🔄 Workflow Process</div>', unsafe_allow_html=True)
        
        workflow_steps = [
            ("1. 📝 Input", "Paste or type clinical notes"),
            ("2. 🔍 Analyze", "ClinicalBERT extracts respiratory conditions"),
            ("3. ✅ Confirm", "Select ICD-10 codes and confirm condition"),
            ("4. 🧺 Map Treatments", "Choose diagnostic and management procedures"),
            ("5. 📎 Upload Evidence", "Attach supporting documentation"),
            ("6. 📄 Export", "Generate PMB-compliant PDF report")
        ]
        
        cols = st.columns(3)
        for i, (step, description) in enumerate(workflow_steps):
            with cols[i % 3]:
                st.markdown(f"""
                <div class="treatment-item">
                <strong>{step}</strong><br>
                {description}
                </div>
                """, unsafe_allow_html=True)
        
        # Quick start
        st.markdown('<div class="section-header">🚀 Quick Start</div>', unsafe_allow_html=True)
        
        if st.button("Start New Case Documentation", type="primary", use_container_width=True):
            st.session_state.current_page = "📝 New Case"
            st.rerun()
    
    def render_new_case_page(self):
        """Render the new case documentation page"""
        st.markdown('<div class="section-header">📝 New Case Documentation</div>', unsafe_allow_html=True)
        
        # Initialize session state
        if 'current_step' not in st.session_state:
            st.session_state.current_step = 1
        if 'clinical_note' not in st.session_state:
            st.session_state.clinical_note = ""
        if 'detected_condition' not in st.session_state:
            st.session_state.detected_condition = None
        if 'selected_icd_codes' not in st.session_state:
            st.session_state.selected_icd_codes = []
        if 'selected_treatments' not in st.session_state:
            st.session_state.selected_treatments = {'diagnostic': [], 'ongoing': []}
        if 'evidence_files' not in st.session_state:
            st.session_state.evidence_files = {}
        
        # Progress indicator
        steps = ["1. Input Note", "2. Analyze", "3. Confirm", "4. Map Treatments", "5. Upload Evidence", "6. Export"]
        progress = st.session_state.current_step / len(steps)
        st.progress(progress)
        
        col1, col2, col3, col4, col5, col6 = st.columns(6)
        for i, step in enumerate(steps, 1):
            with [col1, col2, col3, col4, col5, col6][i-1]:
                if i <= st.session_state.current_step:
                    st.markdown(f"✅ **{step}**")
                else:
                    st.markdown(f"⏳ {step}")
        
        st.markdown("---")
        
        # Step 1: Input Clinical Note
        if st.session_state.current_step == 1:
            self.render_input_step()
        
        # Step 2: Analyze Note
        elif st.session_state.current_step == 2:
            self.render_analysis_step()
        
        # Step 3: Confirm Condition
        elif st.session_state.current_step == 3:
            self.render_confirmation_step()
        
        # Step 4: Map Treatments
        elif st.session_state.current_step == 4:
            self.render_treatment_mapping_step()
        
        # Step 5: Upload Evidence
        elif st.session_state.current_step == 5:
            self.render_evidence_upload_step()
        
        # Step 6: Export
        elif st.session_state.current_step == 6:
            self.render_export_step()
    
    def render_input_step(self):
        """Render the clinical note input step"""
        st.markdown("### Step 1: Input Clinical Note")
        
        st.markdown("""
        <div class="info-box">
        <strong>Instructions:</strong> Paste or type the clinical note below. The system will analyze it to detect respiratory conditions (Asthma, Bronchiectasis, or COPD).
        </div>
        """, unsafe_allow_html=True)
        
        # Text input area
        clinical_note = st.text_area(
            "Patient Notes:",
            value=st.session_state.clinical_note,
            height=200,
            placeholder="Enter the clinical note here...",
            help="Paste the complete clinical note for analysis"
        )
        
        st.session_state.clinical_note = clinical_note
        
        # Example notes
        with st.expander("📋 Example Clinical Notes"):
            examples = [
                "Patient presents with chronic cough, wheezing, and shortness of breath. History of asthma since childhood. Currently on inhaler therapy.",
                "65-year-old male with long history of smoking presents with progressive dyspnea, chronic productive cough. Spirometry shows obstructive pattern consistent with COPD.",
                "Patient with recurrent chest infections, chronic productive cough with purulent sputum. CT chest shows bronchiectasis with dilated airways."
            ]
            
            selected_example = st.selectbox("Select an example:", ["Choose an example..."] + examples)
            if selected_example != "Choose an example...":
                st.session_state.clinical_note = selected_example
                st.rerun()
        
        # Analyze button
        col1, col2, col3 = st.columns([1, 1, 1])
        with col2:
            if st.button("🔍 Analyse Note", type="primary", use_container_width=True, disabled=not clinical_note.strip()):
                if self.clinical_bert and clinical_note.strip():
                    with st.spinner("Analyzing clinical note..."):
                        detected_condition = self.clinical_bert.extract_condition(clinical_note)
                        st.session_state.detected_condition = detected_condition
                        st.session_state.current_step = 2
                        st.rerun()
                else:
                    st.error("Please enter a clinical note to analyze.")
    
    def render_analysis_step(self):
        """Render the analysis results step"""
        st.markdown("### Step 2: Analysis Results")
        
        if st.session_state.detected_condition:
            st.markdown(f"""
            <div class="success-box">
            <h4>✅ Condition Detected</h4>
            <p><strong>Detected Condition:</strong> {st.session_state.detected_condition}</p>
            </div>
            """, unsafe_allow_html=True)
            
            # Show confidence and reasoning
            if hasattr(self.clinical_bert, 'get_analysis_details'):
                details = self.clinical_bert.get_analysis_details()
                if details:
                    st.markdown("**Analysis Details:**")
                    st.json(details)
            
            # Navigation buttons
            col1, col2, col3 = st.columns([1, 1, 1])
            with col1:
                if st.button("⬅️ Back to Input", use_container_width=True):
                    st.session_state.current_step = 1
                    st.rerun()
            
            with col3:
                if st.button("➡️ Confirm Condition", type="primary", use_container_width=True):
                    st.session_state.current_step = 3
                    st.rerun()
        else:
            st.markdown("""
            <div class="warning-box">
            <h4>⚠️ No Condition Detected</h4>
            <p>The system could not detect any of the supported respiratory conditions (Asthma, Bronchiectasis, COPD) in the clinical note.</p>
            </div>
            """, unsafe_allow_html=True)
            
            col1, col2, col3 = st.columns([1, 1, 1])
            with col1:
                if st.button("⬅️ Back to Input", use_container_width=True):
                    st.session_state.current_step = 1
                    st.rerun()
    
    def render_confirmation_step(self):
        """Render the condition confirmation step"""
        st.markdown("### Step 3: Confirm Condition & ICD-10 Codes")
        
        if not st.session_state.detected_condition:
            st.error("No condition detected. Please go back to the analysis step.")
            return
        
        # Get condition data from Authi
        condition_data = self.authi_model.query_condition(st.session_state.detected_condition)
        
        if condition_data:
            st.markdown(f"""
            <div class="condition-card">
            <h4>📋 {condition_data['name']}</h4>
            <p><strong>Detected Condition:</strong> {st.session_state.detected_condition}</p>
            </div>
            """, unsafe_allow_html=True)
            
            # ICD-10 codes selection
            st.markdown("**Select ICD-10 Code(s):**")
            
            icd_options = []
            for i, (code, desc) in enumerate(zip(condition_data['icd_codes'], condition_data['descriptions'])):
                icd_options.append(f"{code}: {desc}")
            
            selected_icd_indices = st.multiselect(
                "Choose applicable ICD-10 codes:",
                range(len(icd_options)),
                format_func=lambda x: icd_options[x],
                default=st.session_state.selected_icd_codes
            )
            
            st.session_state.selected_icd_codes = selected_icd_indices
            
            # Show selected codes
            if selected_icd_indices:
                st.markdown("**Selected ICD-10 Codes:**")
                for idx in selected_icd_indices:
                    st.markdown(f"• {icd_options[idx]}")
            
            # Navigation buttons
            col1, col2, col3 = st.columns([1, 1, 1])
            with col1:
                if st.button("⬅️ Back to Analysis", use_container_width=True):
                    st.session_state.current_step = 2
                    st.rerun()
            
            with col3:
                if st.button("➡️ Map Treatments", type="primary", use_container_width=True, disabled=not selected_icd_indices):
                    st.session_state.current_step = 4
                    st.rerun()
        else:
            st.error(f"Condition '{st.session_state.detected_condition}' not found in Authi database.")
    
    def render_treatment_mapping_step(self):
        """Render the treatment mapping step"""
        st.markdown("### Step 4: Map PMB Treatment Baskets")
        
        if not st.session_state.detected_condition or not st.session_state.selected_icd_codes:
            st.error("Please complete the previous steps first.")
            return
        
        condition_data = self.authi_model.query_condition(st.session_state.detected_condition)
        
        if condition_data:
            # Diagnostic Basket
            st.markdown("#### 🩺 Diagnostic Basket")
            st.markdown("Select diagnostic procedures/tests:")
            
            diagnostic_procedures = condition_data['diagnostic_basket']['procedures']
            for i, proc in enumerate(diagnostic_procedures):
                col1, col2, col3 = st.columns([3, 1, 1])
                
                with col1:
                    st.markdown(f"**{proc['description']}**")
                    st.markdown(f"Code: {proc['code']} | Coverage: {proc['coverage_count']}")
                
                with col2:
                    selected = st.checkbox(f"Select", key=f"diag_{i}")
                    if selected:
                        if i not in st.session_state.selected_treatments['diagnostic']:
                            st.session_state.selected_treatments['diagnostic'].append(i)
                    else:
                        if i in st.session_state.selected_treatments['diagnostic']:
                            st.session_state.selected_treatments['diagnostic'].remove(i)
                
                with col3:
                    if i in st.session_state.selected_treatments['diagnostic']:
                        quantity = st.number_input(
                            "Quantity",
                            min_value=1,
                            max_value=proc['coverage_count'],
                            value=1,
                            key=f"diag_qty_{i}"
                        )
            
            st.markdown("---")
            
            # Ongoing Management Basket
            st.markdown("#### 🔄 Ongoing Management Basket")
            st.markdown("Select ongoing management procedures/tests:")
            
            ongoing_procedures = condition_data['ongoing_management_basket']['procedures']
            for i, proc in enumerate(ongoing_procedures):
                col1, col2, col3 = st.columns([3, 1, 1])
                
                with col1:
                    st.markdown(f"**{proc['description']}**")
                    st.markdown(f"Code: {proc['code']} | Coverage: {proc['coverage_count']}")
                    if proc.get('specialist_coverage'):
                        st.markdown(f"Specialist Coverage: {proc['specialist_coverage']}/year")
                
                with col2:
                    selected = st.checkbox(f"Select", key=f"ongoing_{i}")
                    if selected:
                        if i not in st.session_state.selected_treatments['ongoing']:
                            st.session_state.selected_treatments['ongoing'].append(i)
                    else:
                        if i in st.session_state.selected_treatments['ongoing']:
                            st.session_state.selected_treatments['ongoing'].remove(i)
                
                with col3:
                    if i in st.session_state.selected_treatments['ongoing']:
                        quantity = st.number_input(
                            "Quantity",
                            min_value=1,
                            max_value=proc['coverage_count'],
                            value=1,
                            key=f"ongoing_qty_{i}"
                        )
            
            # Navigation buttons
            col1, col2, col3 = st.columns([1, 1, 1])
            with col1:
                if st.button("⬅️ Back to Confirmation", use_container_width=True):
                    st.session_state.current_step = 3
                    st.rerun()
            
            with col3:
                if st.button("➡️ Upload Evidence", type="primary", use_container_width=True):
                    st.session_state.current_step = 5
                    st.rerun()
    
    def render_evidence_upload_step(self):
        """Render the evidence upload step"""
        st.markdown("### Step 5: Upload Supporting Evidence")
        
        st.markdown("""
        <div class="info-box">
        <strong>Instructions:</strong> Upload supporting evidence for each selected treatment. 
        This can include lab results, images, clinical notes, or other relevant documentation.
        </div>
        """, unsafe_allow_html=True)
        
        # Get selected treatments
        condition_data = self.authi_model.query_condition(st.session_state.detected_condition)
        
        if condition_data:
            # Diagnostic evidence
            if st.session_state.selected_treatments['diagnostic']:
                st.markdown("#### 🩺 Diagnostic Evidence")
                
                for idx in st.session_state.selected_treatments['diagnostic']:
                    proc = condition_data['diagnostic_basket']['procedures'][idx]
                    st.markdown(f"**{proc['description']}**")
                    
                    uploaded_files = st.file_uploader(
                        f"Upload evidence for {proc['description']}",
                        type=['pdf', 'png', 'jpg', 'jpeg', 'docx', 'txt'],
                        accept_multiple_files=True,
                        key=f"diag_evidence_{idx}"
                    )
                    
                    if uploaded_files:
                        st.session_state.evidence_files[f"diag_{idx}"] = uploaded_files
                        st.success(f"✅ {len(uploaded_files)} file(s) uploaded")
            
            # Ongoing management evidence
            if st.session_state.selected_treatments['ongoing']:
                st.markdown("#### 🔄 Ongoing Management Evidence")
                
                for idx in st.session_state.selected_treatments['ongoing']:
                    proc = condition_data['ongoing_management_basket']['procedures'][idx]
                    st.markdown(f"**{proc['description']}**")
                    
                    uploaded_files = st.file_uploader(
                        f"Upload evidence for {proc['description']}",
                        type=['pdf', 'png', 'jpg', 'jpeg', 'docx', 'txt'],
                        accept_multiple_files=True,
                        key=f"ongoing_evidence_{idx}"
                    )
                    
                    if uploaded_files:
                        st.session_state.evidence_files[f"ongoing_{idx}"] = uploaded_files
                        st.success(f"✅ {len(uploaded_files)} file(s) uploaded")
            
            # Navigation buttons
            col1, col2, col3 = st.columns([1, 1, 1])
            with col1:
                if st.button("⬅️ Back to Treatments", use_container_width=True):
                    st.session_state.current_step = 4
                    st.rerun()
            
            with col3:
                if st.button("➡️ Generate Report", type="primary", use_container_width=True):
                    st.session_state.current_step = 6
                    st.rerun()
    
    def render_export_step(self):
        """Render the final export step"""
        st.markdown("### Step 6: Generate PMB-Compliant Report")
        
        # Summary of the case
        st.markdown("#### 📋 Case Summary")
        
        condition_data = self.authi_model.query_condition(st.session_state.detected_condition)
        
        summary_data = {
            "Clinical Note": st.session_state.clinical_note[:100] + "..." if len(st.session_state.clinical_note) > 100 else st.session_state.clinical_note,
            "Detected Condition": st.session_state.detected_condition,
            "Selected ICD-10 Codes": len(st.session_state.selected_icd_codes),
            "Diagnostic Procedures": len(st.session_state.selected_treatments['diagnostic']),
            "Ongoing Management Procedures": len(st.session_state.selected_treatments['ongoing']),
            "Evidence Files": sum(len(files) for files in st.session_state.evidence_files.values())
        }
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**Case Details:**")
            for key, value in summary_data.items():
                st.markdown(f"• **{key}:** {value}")
        
        with col2:
            st.markdown("**Selected ICD-10 Codes:**")
            if condition_data and st.session_state.selected_icd_codes:
                for idx in st.session_state.selected_icd_codes:
                    code = condition_data['icd_codes'][idx]
                    desc = condition_data['descriptions'][idx]
                    st.markdown(f"• {code}: {desc}")
        
        # Generate PDF button
        st.markdown("---")
        
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            if st.button("📄 Generate PDF Report", type="primary", use_container_width=True):
                with st.spinner("Generating PDF report..."):
                    try:
                        # Generate PDF
                        pdf_buffer = self.pdf_generator.generate_report(
                            clinical_note=st.session_state.clinical_note,
                            condition_data=condition_data,
                            selected_icd_codes=st.session_state.selected_icd_codes,
                            selected_treatments=st.session_state.selected_treatments,
                            evidence_files=st.session_state.evidence_files
                        )
                        
                        # Download button
                        st.download_button(
                            label="📥 Download PDF Report",
                            data=pdf_buffer.getvalue(),
                            file_name=f"PMB_Report_{st.session_state.detected_condition}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf",
                            mime="application/pdf",
                            use_container_width=True
                        )
                        
                        st.success("✅ PDF report generated successfully!")
                        
                    except Exception as e:
                        st.error(f"❌ Error generating PDF: {str(e)}")
        
        # Navigation buttons
        col1, col2, col3 = st.columns([1, 1, 1])
        with col1:
            if st.button("⬅️ Back to Evidence", use_container_width=True):
                st.session_state.current_step = 5
                st.rerun()
        
        with col3:
            if st.button("🆕 Start New Case", type="secondary", use_container_width=True):
                st.session_state.clear()
                st.rerun()
    
    def render_analytics_page(self):
        """Render the analytics page"""
        st.markdown('<div class="section-header">📊 Analytics & Statistics</div>', unsafe_allow_html=True)
        
        if self.authi_model:
            stats = self.authi_model.get_statistics()
            
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric("Total Conditions", stats['total_conditions'])
            
            with col2:
                st.metric("Total Procedures", stats['total_procedures'])
            
            with col3:
                st.metric("Diagnostic Procedures", stats['total_diagnostic_procedures'])
            
            with col4:
                st.metric("Ongoing Procedures", stats['total_ongoing_management_procedures'])
            
            # Conditions breakdown
            st.markdown("#### 📋 Available Conditions")
            conditions = self.authi_model.list_conditions()
            
            for condition in conditions:
                with st.expander(f"📄 {condition}"):
                    summary = self.authi_model.get_condition_summary(condition)
                    st.text(summary)
    
    def render_settings_page(self):
        """Render the settings page"""
        st.markdown('<div class="section-header">⚙️ Settings</div>', unsafe_allow_html=True)
        
        st.markdown("#### 🔧 Model Configuration")
        
        # ClinicalBERT settings
        st.markdown("**ClinicalBERT Settings:**")
        confidence_threshold = st.slider("Confidence Threshold", 0.0, 1.0, 0.7, 0.1)
        
        # Authi settings
        st.markdown("**Authi 1.0 Settings:**")
        show_all_icd_codes = st.checkbox("Show all ICD-10 codes", value=True)
        
        st.markdown("#### 📁 Data Management")
        
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("🔄 Reload Data", use_container_width=True):
                try:
                    self.initialize_models()
                    st.success("✅ Data reloaded successfully!")
                except Exception as e:
                    st.error(f"❌ Error reloading data: {str(e)}")
        
        with col2:
            if st.button("📤 Export Data", use_container_width=True):
                try:
                    self.authi_model.export_data("authi_export_backup.json")
                    st.success("✅ Data exported successfully!")
                except Exception as e:
                    st.error(f"❌ Error exporting data: {str(e)}")
    
    def run(self):
        """Main application runner"""
        # Render sidebar and get current page
        current_page = self.render_sidebar()
        
        # Route to appropriate page
        if current_page == "🏠 Home":
            self.render_home_page()
        elif current_page == "📝 New Case":
            self.render_new_case_page()
        elif current_page == "📊 Analytics":
            self.render_analytics_page()
        elif current_page == "⚙️ Settings":
            self.render_settings_page()

def main():
    """Main function"""
    app = SaluLinkApp()
    app.run()

if __name__ == "__main__":
    main()
