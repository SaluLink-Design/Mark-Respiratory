# SaluLink Specialist Aid Documentation App

**Respiratory System Conditions - PMB Compliance Tool**

A comprehensive application that assists medical specialists in documenting respiratory system cases for Prescribed Minimum Benefits (PMB) compliance using AI-powered analysis and automated treatment mapping.

## 🏥 Overview

SaluLink integrates ClinicalBERT for clinical note analysis and Authi 1.0 for PMB compliance guidance, specifically designed for three chronic respiratory conditions:

- **Asthma** - Allergic, nonallergic, mixed, and unspecified asthma
- **Bronchiectasis** - Congenital and acquired bronchiectasis  
- **Chronic Obstructive Pulmonary Disease (COPD)** - Various forms of emphysema and chronic obstructive pulmonary disease

## 🚀 Features

### Core Functionality

- **AI-Powered Analysis**: ClinicalBERT extracts respiratory conditions from clinical notes
- **PMB Compliance**: Authi 1.0 maps conditions to ICD-10 codes and treatment baskets
- **Treatment Mapping**: Automated mapping to diagnostic and ongoing management procedures
- **Evidence Management**: Upload and attach supporting documentation
- **PDF Export**: Generate comprehensive PMB-compliant reports

### User Interface

- **Modern Design**: Clean, intuitive interface matching medical workflow
- **Step-by-Step Process**: Guided workflow from note input to report generation
- **Real-time Validation**: Immediate feedback on condition detection and treatment selection
- **Responsive Layout**: Optimized for desktop and tablet use

## 📋 Workflow Process

1. **📝 Input Clinical Note**: Paste or type clinical notes into the system
2. **🔍 AI Analysis**: ClinicalBERT analyzes the note for respiratory conditions
3. **✅ Condition Confirmation**: Select appropriate ICD-10 codes
4. **🧺 Treatment Mapping**: Choose diagnostic and ongoing management procedures
5. **📎 Evidence Upload**: Attach supporting documentation for each treatment
6. **📄 PDF Export**: Generate comprehensive PMB-compliant report

## 🛠️ Installation

### Prerequisites

- Python 3.7 or higher
- Required CSV data files:
  - `Respiratory System Condtions.csv`
  - `Respiratory System Treatment.csv .csv`

### Quick Start

1. **Clone or download the project files**

2. **Install dependencies**:

   ```bash
   pip install -r salulink_requirements.txt
   ```

3. **Ensure data files are present**:
   - Place both CSV files in the project directory
   - Verify file names match exactly (including spaces and extensions)

4. **Launch the application**:

   ```bash
   python launch_salulink.py
   ```

   Or directly with Streamlit:

   ```bash
   streamlit run salulink_app.py
   ```

5. **Access the app**:
   - Open your browser to `http://localhost:8501`
   - The app will automatically load with all components initialized

## 📁 Project Structure

```
SaluLink/
├── salulink_app.py              # Main Streamlit application
├── clinical_bert_integration.py # ClinicalBERT processor
├── pdf_generator.py            # PDF report generator
├── authi_model.py              # Authi 1.0 model (existing)
├── launch_salulink.py         # Application launcher
├── salulink_requirements.txt   # Python dependencies
├── Respiratory System Condtions.csv      # Conditions data
├── Respiratory System Treatment.csv .csv # Treatment data
└── README.md                   # This file
```

## 🔧 Configuration

### Model Settings

- **ClinicalBERT**: Rule-based condition extraction (configurable keywords)
- **Authi 1.0**: Automatic PMB treatment basket mapping
- **PDF Generator**: Customizable report templates and styling

### Data Sources

- **Conditions**: ICD-10 codes and descriptions for respiratory conditions
- **Treatments**: Diagnostic and ongoing management procedure baskets
- **Coverage**: PMB-compliant procedure codes and coverage limits

## 📊 Supported Conditions

### Asthma (J45.x, J46)

- Predominantly allergic asthma (J45.0)
- Nonallergic asthma (J45.1)
- Mixed asthma (J45.8)
- Asthma, unspecified (J45.9)
- Status asthmaticus (J46)

### Bronchiectasis (J47, Q33.4)

- Bronchiectasis (J47)
- Congenital bronchiectasis (Q33.4)

### COPD (J43.x, J44.x)

- MacLeod's syndrome (J43.0)
- Panlobular emphysema (J43.1)
- Centrilobular emphysema (J43.2)
- Other emphysema (J43.8)
- Emphysema, unspecified (J43.9)
- COPD with acute lower respiratory infection (J44.0)
- COPD with acute exacerbation (J44.1)
- Other specified COPD (J44.8)
- COPD, unspecified (J44.9)

## 🧪 Testing

### Test Clinical Notes

The app includes example clinical notes for testing:

1. **Asthma Example**:

   ```
   Patient presents with chronic cough, wheezing, and shortness of breath. 
   History of asthma since childhood. Currently on inhaler therapy.
   ```

2. **COPD Example**:

   ```
   65-year-old male with long history of smoking presents with progressive 
   dyspnea, chronic productive cough. Spirometry shows obstructive pattern 
   consistent with COPD.
   ```

3. **Bronchiectasis Example**:

   ```
   Patient with recurrent chest infections, chronic productive cough with 
   purulent sputum. CT chest shows bronchiectasis with dilated airways.
   ```

### Manual Testing

Run individual components:

```bash
# Test ClinicalBERT
python clinical_bert_integration.py

# Test PDF Generator
python pdf_generator.py

# Test Authi Model
python authi_model.py
```

## 📄 Report Generation

### PDF Report Contents

1. **Clinical Note**: Original specialist note
2. **Condition Confirmation**: Detected condition and selected ICD-10 codes
3. **Diagnostic Basket**: Selected diagnostic procedures with codes and coverage
4. **Ongoing Management Basket**: Selected management procedures with codes and coverage
5. **Supporting Evidence**: List of uploaded documentation
6. **PMB Compliance Statement**: Compliance verification and disclaimers

### Export Features

- **Automatic Naming**: Reports named with condition and timestamp
- **Professional Formatting**: Medical-grade document layout
- **Compliance Verification**: Built-in PMB compliance checks
- **Evidence Integration**: References to uploaded supporting files

## ⚠️ Important Disclaimers

### Medical Disclaimer

- **Not a Medical Device**: This app is for documentation assistance only
- **No Medical Advice**: Does not provide medical diagnosis or treatment recommendations
- **Professional Responsibility**: Final medical decisions remain with the practitioner

### PMB Compliance

- **Documentation Tool**: Assists in creating PMB-compliant documentation
- **No Direct Submission**: Does not submit claims to medical aids
- **Verification Required**: All information should be verified before submission

### Data Privacy

- **Local Processing**: All analysis performed locally
- **No Data Transmission**: Clinical notes are not sent to external servers
- **Secure Storage**: Temporary files are automatically cleaned up

## 🔍 Troubleshooting

### Common Issues

1. **CSV Files Not Found**:
   - Ensure both CSV files are in the project directory
   - Check file names match exactly (including spaces and extensions)

2. **Dependencies Missing**:
   - Run `pip install -r salulink_requirements.txt`
   - Ensure Python 3.7+ is installed

3. **Port Already in Use**:
   - Change port in `launch_salulink.py` or kill existing Streamlit processes
   - Use `streamlit run salulink_app.py --server.port 8502`

4. **PDF Generation Errors**:
   - Check file permissions in the project directory
   - Ensure sufficient disk space for temporary files

### Performance Optimization

- **Large Files**: Limit evidence file sizes to reasonable amounts
- **Memory Usage**: Close other applications if experiencing slowdowns
- **Browser**: Use modern browsers (Chrome, Firefox, Safari, Edge)

## 🤝 Support

### Getting Help

- **Documentation**: Refer to this README and inline help text
- **Examples**: Use provided test cases and sample data
- **Logs**: Check console output for error messages

### Contributing

This is a specialized medical documentation tool. For improvements or bug reports:

1. Document the issue clearly
2. Include sample data (anonymized)
3. Specify the expected vs. actual behavior

## 📈 Future Enhancements

### Planned Features

- **Additional Conditions**: Expand beyond respiratory conditions
- **Enhanced AI**: Integration with more sophisticated clinical NLP models
- **Batch Processing**: Handle multiple cases simultaneously
- **Custom Templates**: User-customizable report formats
- **Integration**: API for integration with existing medical systems

### Technical Roadmap

- **Performance**: Optimize for larger datasets
- **Security**: Enhanced data encryption and privacy features
- **Accessibility**: Improved accessibility compliance
- **Mobile**: Mobile-responsive design improvements

## 📝 License

This application is designed for medical documentation assistance and PMB compliance. Please ensure compliance with local medical regulations and data protection laws when using this tool.

---

**SaluLink Specialist Aid Documentation App v1.0**  
*Respiratory System Conditions - PMB Compliance Tool*

For PMB compliance documentation assistance only. This app does not submit requests to medical aids.
