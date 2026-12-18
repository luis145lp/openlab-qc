# OpenLab QC 🔬

**An open-source toolkit for analytical laboratory quality control.**

OpenLab QC is a community-driven project to develop accessible software tools for analytical laboratories. It aims to help laboratory professionals perform routine calculations, review quality-control data, and organize technical information.

> **Project status:** Early development. Features listed below are planned unless explicitly marked as implemented.

## 🎯 Mission

Make practical laboratory quality-control tools more accessible through open-source software, clear technical documentation, and community collaboration.

## 🧭 Planned modules

### 1. Analytical Calculator
- Concentration and dilution calculations.
- Unit conversions.
- Common analytical calculations with documented formulas.

### 2. Quality Control
- Duplicate-result evaluation.
- Fortification and recovery calculations.
- Quality-control data summaries.
- Control-chart support.

### 3. Equipment Verification
- Gravimetric micropipette verification calculations.
- Processing of weighing data.
- Summary of verification results.

### 4. Laboratory Reports
- Structured calculation summaries.
- Exportable reports.
- Traceable input data and calculation steps.

### 5. Technical Documentation
- User guides.
- Formula references and worked examples.
- Development and contribution documentation.

## 🛠️ Technology

The initial implementation is planned in **Python**. The project will add dependencies and other technologies only when they are needed and documented.

## 🚀 Run the SO₂ prototype locally

Python 3.10 or newer is required.

```bash
git clone https://github.com/luis145lp/openlab-qc.git
cd openlab-qc
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -e ".[app,dev]"
streamlit run app.py
```

The Streamlit prototype includes individual SO₂ calculations for ACC-003 and ACC-007, duplicate evaluation, and fortification recovery. It runs locally and does not persist analytical records.

## 🤝 Contributing

Contributions from developers, laboratory professionals, students, and researchers are welcome.

You can contribute by:
- Reporting bugs or suggesting features through GitHub Issues.
- Improving documentation and examples.
- Adding tests.
- Submitting code changes through Pull Requests.

For substantial changes, please open an Issue first so the proposal can be discussed.

## 🔬 Scientific and quality disclaimer

OpenLab QC is an independent educational and software-development project. It is not currently validated, accredited, or approved for official laboratory reporting. Users must independently review formulas, assumptions, units, and outputs before using any tool in operational work. The software does not replace validated methods, laboratory procedures, professional judgment, or applicable regulatory requirements.

No confidential, proprietary, or personally identifiable laboratory data should be committed to this public repository. Use synthetic or properly anonymized examples.

## 📄 License

This project is distributed under the MIT License. See [LICENSE](LICENSE) for details.

## 👨‍🔬 Maintainer

Created and maintained by [@luis145lp](https://github.com/luis145lp).

---

*Building accessible tools for better analytical laboratory quality control.*
