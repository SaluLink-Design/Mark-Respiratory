"""
PDF Generator Module
Generates PMB-compliant PDF reports for medical scheme claims
"""

from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.platypus import Image as RLImage
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT, TA_JUSTIFY
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from io import BytesIO
import base64
from datetime import datetime
from typing import Dict, List, Optional, Any
import os

class PDFGenerator:
    """PDF generator for PMB-compliant medical reports"""
    
    def __init__(self):
        self.styles = getSampleStyleSheet()
        self.setup_custom_styles()
    
    def setup_custom_styles(self):
        """Setup custom paragraph styles"""
        # Title style
        self.styles.add(ParagraphStyle(
            name='CustomTitle',
            parent=self.styles['Title'],
            fontSize=18,
            spaceAfter=30,
            alignment=TA_CENTER,
            textColor=colors.HexColor('#1C1C1C')
        ))
        
        # Header style
        self.styles.add(ParagraphStyle(
            name='CustomHeading1',
            parent=self.styles['Heading1'],
            fontSize=14,
            spaceAfter=12,
            spaceBefore=12,
            textColor=colors.HexColor('#1C1C1C'),
            borderWidth=1,
            borderColor=colors.HexColor('#38B6FF'),
            borderPadding=8,
            backColor=colors.HexColor('#F7F9FB')
        ))
        
        # Subheader style
        self.styles.add(ParagraphStyle(
            name='CustomHeading2',
            parent=self.styles['Heading2'],
            fontSize=12,
            spaceAfter=8,
            spaceBefore=8,
            textColor=colors.HexColor('#1C1C1C')
        ))
        
        # Body text style
        self.styles.add(ParagraphStyle(
            name='CustomBody',
            parent=self.styles['Normal'],
            fontSize=10,
            spaceAfter=6,
            alignment=TA_JUSTIFY
        ))
        
        # Code style
        self.styles.add(ParagraphStyle(
            name='CustomCode',
            parent=self.styles['Normal'],
            fontSize=9,
            fontName='Courier',
            backColor=colors.HexColor('#F5F5F5'),
            borderWidth=1,
            borderColor=colors.HexColor('#CCCCCC'),
            borderPadding=4
        ))
    
    def generate_report(self, 
                       clinical_note: str,
                       condition_data: Dict,
                       selected_icd_codes: List[int],
                       selected_treatments: Dict,
                       evidence_files: Dict) -> BytesIO:
        """
        Generate a complete PMB-compliant PDF report
        
        Args:
            clinical_note: Original clinical note
            condition_data: Condition information from Authi
            selected_icd_codes: List of selected ICD-10 code indices
            selected_treatments: Selected treatments for diagnostic and ongoing management
            evidence_files: Uploaded evidence files
            
        Returns:
            BytesIO buffer containing the PDF
        """
        buffer = BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=A4, rightMargin=72, leftMargin=72, topMargin=72, bottomMargin=18)
        
        # Build the story (content)
        story = []
        
        # Add header
        story.extend(self._create_header())
        
        # Add clinical note section
        story.extend(self._create_clinical_note_section(clinical_note))
        
        # Add condition confirmation section
        story.extend(self._create_condition_section(condition_data, selected_icd_codes))
        
        # Add treatment mapping sections
        story.extend(self._create_treatment_sections(condition_data, selected_treatments))
        
        # Add evidence section
        story.extend(self._create_evidence_section(evidence_files))
        
        # Add compliance statement
        story.extend(self._create_compliance_statement())
        
        # Add footer
        story.extend(self._create_footer())
        
        # Build PDF
        doc.build(story)
        
        buffer.seek(0)
        return buffer
    
    def _create_header(self) -> List:
        """Create the report header"""
        elements = []
        
        # Title
        title = Paragraph("SaluLink Specialist Aid Documentation Report", self.styles['CustomTitle'])
        elements.append(title)
        
        # Subtitle
        subtitle = Paragraph("Prescribed Minimum Benefits (PMB) Compliance Report", self.styles['CustomHeading2'])
        elements.append(subtitle)
        
        # Report metadata
        report_date = datetime.now().strftime("%B %d, %Y at %I:%M %p")
        metadata = Paragraph(f"Generated on: {report_date}", self.styles['CustomBody'])
        elements.append(metadata)
        
        elements.append(Spacer(1, 20))
        
        return elements
    
    def _create_clinical_note_section(self, clinical_note: str) -> List:
        """Create the clinical note section"""
        elements = []
        
        # Section header
        header = Paragraph("1. CLINICAL NOTE", self.styles['CustomHeading1'])
        elements.append(header)
        
        # Clinical note content
        note_text = clinical_note.replace('\n', '<br/>')
        note_para = Paragraph(note_text, self.styles['CustomBody'])
        elements.append(note_para)
        
        elements.append(Spacer(1, 20))
        
        return elements
    
    def _create_condition_section(self, condition_data: Dict, selected_icd_codes: List[int]) -> List:
        """Create the condition confirmation section"""
        elements = []
        
        # Section header
        header = Paragraph("2. CONDITION CONFIRMATION", self.styles['CustomHeading1'])
        elements.append(header)
        
        # Condition name
        condition_name = Paragraph(f"<b>Confirmed Condition:</b> {condition_data['name']}", self.styles['CustomBody'])
        elements.append(condition_name)
        
        elements.append(Spacer(1, 10))
        
        # ICD-10 codes table
        if selected_icd_codes:
            icd_header = Paragraph("Selected ICD-10 Codes:", self.styles['CustomHeading2'])
            elements.append(icd_header)
            
            # Create ICD codes table
            icd_data = [['Code', 'Description']]
            for idx in selected_icd_codes:
                code = condition_data['icd_codes'][idx]
                desc = condition_data['descriptions'][idx]
                icd_data.append([code, desc])
            
            icd_table = Table(icd_data, colWidths=[1.5*inch, 4*inch])
            icd_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#38B6FF')),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 10),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                ('GRID', (0, 0), (-1, -1), 1, colors.black)
            ]))
            
            elements.append(icd_table)
        
        elements.append(Spacer(1, 20))
        
        return elements
    
    def _create_treatment_sections(self, condition_data: Dict, selected_treatments: Dict) -> List:
        """Create treatment mapping sections"""
        elements = []
        
        # Diagnostic Basket Section
        if selected_treatments['diagnostic']:
            diag_header = Paragraph("3. DIAGNOSTIC BASKET", self.styles['CustomHeading1'])
            elements.append(diag_header)
            
            diag_procedures = condition_data['diagnostic_basket']['procedures']
            
            for idx in selected_treatments['diagnostic']:
                proc = diag_procedures[idx]
                
                # Procedure header
                proc_header = Paragraph(f"<b>{proc['description']}</b>", self.styles['CustomHeading2'])
                elements.append(proc_header)
                
                # Procedure details
                details_data = [
                    ['Code:', proc['code']],
                    ['Coverage:', f"{proc['coverage_count']} procedure(s)"]
                ]
                
                details_table = Table(details_data, colWidths=[1*inch, 2*inch])
                details_table.setStyle(TableStyle([
                    ('ALIGN', (0, 0), (0, -1), 'LEFT'),
                    ('ALIGN', (1, 0), (1, -1), 'LEFT'),
                    ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
                    ('FONTSIZE', (0, 0), (-1, -1), 9),
                    ('LEFTPADDING', (0, 0), (-1, -1), 0),
                    ('RIGHTPADDING', (0, 0), (-1, -1), 6),
                    ('TOPPADDING', (0, 0), (-1, -1), 2),
                    ('BOTTOMPADDING', (0, 0), (-1, -1), 2)
                ]))
                
                elements.append(details_table)
                elements.append(Spacer(1, 10))
        
        # Ongoing Management Basket Section
        if selected_treatments['ongoing']:
            ongoing_header = Paragraph("4. ONGOING MANAGEMENT BASKET", self.styles['CustomHeading1'])
            elements.append(ongoing_header)
            
            ongoing_procedures = condition_data['ongoing_management_basket']['procedures']
            
            for idx in selected_treatments['ongoing']:
                proc = ongoing_procedures[idx]
                
                # Procedure header
                proc_header = Paragraph(f"<b>{proc['description']}</b>", self.styles['CustomHeading2'])
                elements.append(proc_header)
                
                # Procedure details
                details_data = [
                    ['Code:', proc['code']],
                    ['Coverage:', f"{proc['coverage_count']} procedure(s)"]
                ]
                
                if proc.get('specialist_coverage'):
                    details_data.append(['Specialist Coverage:', f"{proc['specialist_coverage']} per year"])
                
                details_table = Table(details_data, colWidths=[1*inch, 2*inch])
                details_table.setStyle(TableStyle([
                    ('ALIGN', (0, 0), (0, -1), 'LEFT'),
                    ('ALIGN', (1, 0), (1, -1), 'LEFT'),
                    ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
                    ('FONTSIZE', (0, 0), (-1, -1), 9),
                    ('LEFTPADDING', (0, 0), (-1, -1), 0),
                    ('RIGHTPADDING', (0, 0), (-1, -1), 6),
                    ('TOPPADDING', (0, 0), (-1, -1), 2),
                    ('BOTTOMPADDING', (0, 0), (-1, -1), 2)
                ]))
                
                elements.append(details_table)
                elements.append(Spacer(1, 10))
        
        elements.append(Spacer(1, 20))
        
        return elements
    
    def _create_evidence_section(self, evidence_files: Dict) -> List:
        """Create the evidence section"""
        elements = []
        
        if evidence_files:
            evidence_header = Paragraph("5. SUPPORTING EVIDENCE", self.styles['CustomHeading1'])
            elements.append(evidence_header)
            
            evidence_note = Paragraph(
                "The following supporting evidence has been provided for the selected treatments:",
                self.styles['CustomBody']
            )
            elements.append(evidence_note)
            
            elements.append(Spacer(1, 10))
            
            # List evidence files
            for treatment_key, files in evidence_files.items():
                if files:
                    treatment_type = "Diagnostic" if treatment_key.startswith("diag_") else "Ongoing Management"
                    treatment_header = Paragraph(f"<b>{treatment_type} Evidence:</b>", self.styles['CustomHeading2'])
                    elements.append(treatment_header)
                    
                    for file in files:
                        file_info = Paragraph(f"• {file.name} ({file.size} bytes)", self.styles['CustomBody'])
                        elements.append(file_info)
                    
                    elements.append(Spacer(1, 5))
        else:
            evidence_header = Paragraph("5. SUPPORTING EVIDENCE", self.styles['CustomHeading1'])
            elements.append(evidence_header)
            
            no_evidence = Paragraph(
                "No supporting evidence files were uploaded for this case.",
                self.styles['CustomBody']
            )
            elements.append(no_evidence)
        
        elements.append(Spacer(1, 20))
        
        return elements
    
    def _create_compliance_statement(self) -> List:
        """Create the PMB compliance statement"""
        elements = []
        
        compliance_header = Paragraph("6. PMB COMPLIANCE STATEMENT", self.styles['CustomHeading1'])
        elements.append(compliance_header)
        
        compliance_text = """
        This report has been generated using SaluLink Specialist Aid Documentation App 
        to assist in documenting respiratory system cases for Prescribed Minimum Benefits (PMB) compliance.
        
        The system has analyzed the clinical note using ClinicalBERT for condition extraction 
        and Authi 1.0 for PMB treatment basket mapping. All selected treatments are 
        condition-specific and reflect the data in the Respiratory System Treatment database.
        
        <b>Important:</b> This app does not submit requests to medical aids. 
        It assists in documentation for PMB compliance only. The final claim 
        submission remains the responsibility of the medical practitioner.
        """
        
        compliance_para = Paragraph(compliance_text, self.styles['CustomBody'])
        elements.append(compliance_para)
        
        elements.append(Spacer(1, 20))
        
        return elements
    
    def _create_footer(self) -> List:
        """Create the report footer"""
        elements = []
        
        footer_text = f"""
        <b>SaluLink Specialist Aid Documentation App v1.0</b><br/>
        Generated on {datetime.now().strftime("%B %d, %Y at %I:%M %p")}<br/>
        For PMB compliance documentation assistance only
        """
        
        footer = Paragraph(footer_text, self.styles['CustomBody'])
        elements.append(footer)
        
        return elements
    
    def create_summary_table(self, condition_data: Dict, selected_treatments: Dict) -> Table:
        """Create a summary table of selected treatments"""
        summary_data = [['Treatment Type', 'Procedure', 'Code', 'Coverage']]
        
        # Add diagnostic treatments
        if selected_treatments['diagnostic']:
            diag_procedures = condition_data['diagnostic_basket']['procedures']
            for idx in selected_treatments['diagnostic']:
                proc = diag_procedures[idx]
                summary_data.append([
                    'Diagnostic',
                    proc['description'],
                    proc['code'],
                    f"{proc['coverage_count']} procedure(s)"
                ])
        
        # Add ongoing management treatments
        if selected_treatments['ongoing']:
            ongoing_procedures = condition_data['ongoing_management_basket']['procedures']
            for idx in selected_treatments['ongoing']:
                proc = ongoing_procedures[idx]
                coverage_text = f"{proc['coverage_count']} procedure(s)"
                if proc.get('specialist_coverage'):
                    coverage_text += f" + {proc['specialist_coverage']}/year specialist"
                
                summary_data.append([
                    'Ongoing Management',
                    proc['description'],
                    proc['code'],
                    coverage_text
                ])
        
        summary_table = Table(summary_data, colWidths=[1.5*inch, 2.5*inch, 1*inch, 1.5*inch])
        summary_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#38B6FF')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 9),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#F8F9FA')])
        ]))
        
        return summary_table

def main():
    """Test the PDF generator"""
    generator = PDFGenerator()
    
    # Test data
    test_clinical_note = """
    Patient presents with chronic cough, wheezing, and shortness of breath. 
    History of asthma since childhood. Currently on inhaler therapy with 
    albuterol. Spirometry shows mild obstruction consistent with asthma.
    """
    
    test_condition_data = {
        'name': 'Asthma',
        'icd_codes': ['J45.0', 'J45.1', 'J45.8', 'J45.9'],
        'descriptions': [
            'Predominantly allergic asthma',
            'Nonallergic asthma', 
            'Mixed asthma',
            'Asthma, unspecified'
        ],
        'diagnostic_basket': {
            'procedures': [
                {
                    'description': 'Flow volume test',
                    'code': '1188 or 1186',
                    'coverage_count': 1
                },
                {
                    'description': 'Peak flow',
                    'code': '1192',
                    'coverage_count': 1
                }
            ]
        },
        'ongoing_management_basket': {
            'procedures': [
                {
                    'description': 'Flow volume test',
                    'code': '1188 or 1186',
                    'coverage_count': 2,
                    'specialist_coverage': 2
                },
                {
                    'description': 'Peak flow',
                    'code': '1192',
                    'coverage_count': 3
                }
            ]
        }
    }
    
    test_selected_icd_codes = [0, 1]  # J45.0 and J45.1
    test_selected_treatments = {
        'diagnostic': [0],  # Flow volume test
        'ongoing': [0, 1]   # Both ongoing procedures
    }
    test_evidence_files = {}
    
    print("📄 Testing PDF Generator")
    print("=" * 30)
    
    try:
        pdf_buffer = generator.generate_report(
            test_clinical_note,
            test_condition_data,
            test_selected_icd_codes,
            test_selected_treatments,
            test_evidence_files
        )
        
        print(f"✅ PDF generated successfully! Size: {len(pdf_buffer.getvalue())} bytes")
        
        # Save test PDF
        with open("test_report.pdf", "wb") as f:
            f.write(pdf_buffer.getvalue())
        
        print("💾 Test PDF saved as 'test_report.pdf'")
        
    except Exception as e:
        print(f"❌ Error generating PDF: {str(e)}")

if __name__ == "__main__":
    main()
