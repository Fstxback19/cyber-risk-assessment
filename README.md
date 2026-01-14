# 🛡️ Dynamic Cyber Risk Assessment System

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![ML](https://img.shields.io/badge/ML-Random%20Forest-orange.svg)](https://scikit-learn.org)

> Advanced cyber risk assessment system combining classical risk models with machine learning, network analysis, clustering, and anomaly detection for corporate network environments.

![Dashboard Preview](cyber_risk_dashboard.png)

## 📋 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Risk Calculation Methodology](#-risk-calculation-methodology)
- [Installation](#-installation)
- [Usage](#-usage)
- [Project Structure](#-project-structure)
- [Output Examples](#-output-examples)
- [Technologies](#-technologies)
- [Contributing](#-contributing)
- [License](#-license)

## 🎯 Overview

This project implements a comprehensive cyber risk assessment system for **TechCorp Industries** corporate network. It evaluates security risks across 20+ network assets using a hybrid approach that combines:

- **Classical Risk Formula:** `R = P(threat) × I(impact) × V(vulnerability) × E(exposure)`
- **Machine Learning:** Random Forest regression for risk prediction
- **Anomaly Detection:** Isolation Forest for identifying unusual risk patterns
- **Network Analysis:** Graph-based centrality metrics for understanding asset interconnections

### Key Results

| Metric | Value |
|--------|-------|
| ML Model R² Score | 0.86 |
| Assets Analyzed | 20 |
| CVE Database | 150 entries |
| Anomalies Detected | 3 |

## ✨ Features

### 🏢 Corporate Network Simulation
- Domain Controllers, Database Servers, Web Servers
- Firewalls, Switches, Mail Servers
- Workstations, IoT Devices, Printers
- Realistic network topology with 25+ connections

### 🔍 CVE Threat Database
- 150 auto-generated realistic CVE entries
- 9 vulnerability categories (RCE, SQLi, XSS, etc.)
- CVSS scoring, exploit availability tracking
- Temporal distribution over 12 months

### 📊 Risk Assessment Engine
```
Final Risk = (Classical Risk × 0.6 + ML Risk × 0.4) × Seasonal Adjustment
```

- Classical formula with 4 risk factors
- Network centrality impact analysis
- Seasonal threat adjustment
- Risk levels: Critical, High, Medium, Low, Minimal

### 🤖 Machine Learning Pipeline
- **Random Forest Regressor** for risk prediction
- Feature engineering from asset properties
- Train/test split with cross-validation
- Feature importance analysis

### 🔬 Clustering & Anomaly Detection
- **K-Means** clustering for asset segmentation
- **Isolation Forest** for anomaly detection
- Automatic outlier identification
- Cluster profiling and analysis

### 📈 Visualization Suite
- Network topology graph with risk coloring
- Risk distribution by asset type
- Classical vs ML risk comparison
- Risk heatmaps (Asset Type × Location)
- Feature importance charts
- Cluster visualization with anomalies
- CVE analysis dashboard

## 🧮 Risk Calculation Methodology

### Classical Risk Formula

```
R = P × I × V × E
```

| Factor | Description | Calculation Method |
|--------|-------------|-------------------|
| **P** (Threat Probability) | Likelihood of threat occurrence | Based on CVE count and severity |
| **I** (Impact) | Business impact if exploited | Asset criticality score (0-1) |
| **V** (Vulnerability) | Technical vulnerability level | Max CVSS score × exploit factor |
| **E** (Exposure) | Network exposure level | Location-based (DMZ=0.95, Internal=0.60) |

### ML-Enhanced Calculation

```python
final_risk = (classical_risk × 0.6) + (ml_risk × 0.4) × seasonal_adjustment
```

### Seasonal Adjustment Factors

| Month | Factor | Reasoning |
|-------|--------|-----------|
| December | 1.20 | Holiday attacks surge |
| January | 1.15 | Post-holiday vulnerabilities |
| July-August | 0.85 | Lower activity period |

## 🚀 Installation

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Setup

```bash
# Clone the repository
git clone https://github.com/Fstxback19/cyber-risk-assessment.git
cd cyber-risk-assessment

# Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # Linux/Mac
# or
venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt
```

### Requirements

```txt
pandas>=1.5.0
numpy>=1.23.0
matplotlib>=3.6.0
seaborn>=0.12.0
networkx>=2.8.0
scikit-learn>=1.1.0
```

## 💻 Usage

### Basic Usage

```bash
python cyber_risk_assessment.py
```

### Output Files

The system generates the following files:

| File | Description |
|------|-------------|
| `cyber_risk_dashboard.png` | Comprehensive 6-panel dashboard |
| `cve_analysis.png` | CVE database analysis charts |
| `risk_report.csv` | Detailed per-asset risk scores |

### Programmatic Usage

```python
from cyber_risk_assessment import (
    CorporateNetwork, 
    CVEThreatDatabase, 
    RiskAssessmentEngine,
    ClusteringAnalysis,
    RiskVisualization
)

# Initialize components
network = CorporateNetwork()
cve_db = CVEThreatDatabase(num_cves=150)

# Calculate risks
risk_engine = RiskAssessmentEngine(network, cve_db)
risk_scores, feature_importance = risk_engine.calculate_final_risks()

# Perform clustering
clustering = ClusteringAnalysis(risk_scores)
cluster_analysis = clustering.perform_clustering(n_clusters=4)
anomalies = clustering.detect_anomalies(contamination=0.15)

# Generate visualizations
viz = RiskVisualization(network, risk_scores, cve_db, feature_importance)
viz.create_comprehensive_dashboard()
```

### Customization

```python
# Adjust number of CVEs
cve_db = CVEThreatDatabase(num_cves=300)

# Change clustering parameters
clustering.perform_clustering(n_clusters=5)
clustering.detect_anomalies(contamination=0.20)

# Custom output paths
viz.create_comprehensive_dashboard(save_path='my_dashboard.png')
```

## 📁 Project Structure

```
cyber-risk-assessment/
│
├── cyber_risk_assessment.py    # Main application code
├── requirements.txt            # Python dependencies
├── README.md                   # This file
├── LICENSE                     # MIT License
│
├── output/                     # Generated outputs
│   ├── cyber_risk_dashboard.png
│   ├── cve_analysis.png
│   └── risk_report.csv
│
└── docs/                       # Additional documentation
    └── methodology.md
```

### Code Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    Main Application                          │
├─────────────────────────────────────────────────────────────┤
│  CorporateNetwork    │  Creates 20 assets + network graph   │
│  CVEThreatDatabase   │  Generates 150 CVE entries           │
│  RiskAssessmentEngine│  Classical + ML risk calculation     │
│  ClusteringAnalysis  │  K-Means + Isolation Forest          │
│  RiskVisualization   │  8 visualization types               │
└─────────────────────────────────────────────────────────────┘
```

## 📊 Output Examples

### Risk Level Distribution

```
📊 RISK LEVEL DISTRIBUTION:
   Critical: 0 assets
   High: 4 assets
   Medium: 8 assets
   Low: 5 assets
   Minimal: 3 assets
```

### Top Risk Assets

| Asset | Type | Classical | ML | Final Risk |
|-------|------|-----------|-------|------------|
| Customer Portal | Web Server | 0.599 | 0.651 | **0.713** |
| Main Firewall | Firewall | 0.619 | 0.558 | **0.684** |
| Corporate Website | Web Server | 0.587 | 0.490 | **0.630** |
| Production Database | Database | 0.523 | 0.574 | **0.625** |

### Detected Anomalies

```
⚠️ DETECTED ANOMALIES:
   - Core Switch (risk: 0.537)
   - HVAC Control System (risk: 0.153)
   - Network Printer Pool (risk: 0.144)
```

## 🛠 Technologies

| Category | Technologies |
|----------|-------------|
| **Language** | Python 3.8+ |
| **Data Processing** | Pandas, NumPy |
| **Machine Learning** | Scikit-learn (Random Forest, Isolation Forest, K-Means) |
| **Network Analysis** | NetworkX |
| **Visualization** | Matplotlib, Seaborn |

### ML Models Used

| Model | Purpose | Parameters |
|-------|---------|------------|
| Random Forest Regressor | Risk prediction | n_estimators=100, max_depth=10 |
| Isolation Forest | Anomaly detection | contamination=0.15, n_estimators=100 |
| K-Means | Asset clustering | n_clusters=4 |

## 🔮 Future Improvements

- [ ] Real-time CVE feed integration (NVD API)
- [ ] Interactive web dashboard (Dash/Streamlit)
- [ ] MITRE ATT&CK framework mapping
- [ ] Automated remediation recommendations
- [ ] Historical trend analysis
- [ ] Multi-tenant support
- [ ] API endpoints for integration
- [ ] Docker containerization

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Code Style

- Follow PEP 8 guidelines
- Add docstrings to all functions
- Include type hints where applicable
- Write unit tests for new features

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👤 Author

**Nikita Kovalyov**

- GitHub: [@Fstxback19](https://github.com/Fstxback19)
- Email: kovalovnikita56@gmail.com

## 🙏 Acknowledgments

- OWASP for vulnerability classification guidelines
- NIST for risk assessment frameworks
- Scikit-learn community for ML tools
- NetworkX developers for graph analysis capabilities

---

<p align="center">
  <img src="https://img.shields.io/badge/Made%20with-Python-blue.svg" alt="Made with Python">
  <img src="https://img.shields.io/badge/Security-First-red.svg" alt="Security First">
  <img src="https://img.shields.io/badge/ML-Powered-orange.svg" alt="ML Powered">
</p>

<p align="center">
  ⭐ Star this repo if you find it useful! ⭐
</p>
