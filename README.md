# 🚗 Vehicle Import Advisor Expert System

An intelligent expert system designed to guide users through the complex process of importing vehicles into Sri Lanka post-2025 import ban, combining traditional rule-based reasoning with modern AI-powered conversational interfaces.

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/streamlit-1.29.0-red.svg)](https://streamlit.io)
[![Experta](https://img.shields.io/badge/experta-latest-green.svg)](https://github.com/buguroo/experta)

---

## 📑 Table of Contents

1. [Introduction](#introduction)
2. [What is an Expert System?](#what-is-an-expert-system)
3. [The Problem](#the-problem)
4. [The Solution](#the-solution)
5. [Key Features](#key-features)
6. [Installation & Setup](#installation--setup)
7. [How to Run](#how-to-run)

---

## 🎯 Introduction

The **Vehicle Import Advisor Expert System** is a comprehensive tool that helps users navigate Sri Lanka's complex vehicle import regulations and calculate accurate landed costs post-2025 import ban. This system combines the precision of rule-based expert systems with modern web technologies and conversational AI to provide an intuitive, intelligent advisory service.

### Technologies Used

**Backend Expert System:**
- **Experta** - Python expert system library for forward-chaining rule-based inference
- **Python 3.8+** - Core programming language

**Frontend Interfaces:**
- **Streamlit** - Interactive web UI for form-based input
- **OpenAI GPT-4o mini** - Natural language processing for AI chat interface (in `chat_interface.py`)

**Data Processing:**
- **Pandas** - Data manipulation and tabular display
- **python-dateutil** - Advanced date handling and calculations

**Architecture:**
- Rule-based inference engine with forward-chaining logic
- Fact-based knowledge representation
- Sequential tax calculation pipeline
- Dual interface support (form + conversational AI)

---

## 🧠 What is an Expert System?

An **Expert System (ES)** is a branch of Artificial Intelligence that emulates the decision-making ability of a human expert. Unlike standard procedural code, an expert system separates knowledge from the reasoning mechanism.

Traditionally, Expert Systems consist of:

1. **Knowledge Base**: Facts and rules (heuristics) about a specific domain.
2. **Inference Engine**: The logic that applies rules to known facts to deduce new information.
3. **User Interface**: How the user interacts with the system.
4. **Explanation Facility**: The ability to explain why a conclusion was reached.

This project represents a **Modern Expert System**, replacing the traditional static UI with a conversational LLM while keeping the rigorous logic of a rule engine.

### Our Expert System Architecture

```
┌─────────────────────────────────────┐
│      User Interface (Streamlit)     │
│  ┌──────────────────────────────┐  │
│  │   Form-Based Data Entry      │  │
│  │   (app.py)                   │  │
│  └──────────────────────────────┘  │
└──────────┬──────────────────────────┘
           │
           ▼
┌─────────────────────────────────────┐
│   Rules Engine Facade                │
│   (rules_engine.py)                  │
│   VehicleImportAdvisor              │
└──────────┬──────────────────────────┘
           │
           ▼
┌─────────────────────────────────────┐
│  Inference Engine (Experta)         │
│  (Inference_engine.py)              │
│  ┌───────────────────────────────┐ │
│  │  Forward-Chaining Rules:      │ │
│  │  • Eligibility Validation     │ │
│  │  • Age & Type Restrictions    │ │
│  │  • Expat Concession Logic     │ │
│  │  • Sequential Tax Calculation │ │
│  └───────────────────────────────┘ │
└──────────┬──────────────────────────┘
           │
           ▼
┌─────────────────────────────────────┐
│      Knowledge Base (config.py)     │
│  • Tax Rates & Thresholds          │
│  • Vehicle Age Limits              │
│  • Importer Categories             │
│  • Excise Duty Schedules           │
│  • Expat Concession Criteria       │
└─────────────────────────────────────┘
```

**How It Works:**
1. **Fact Declaration**: User inputs are declared as facts in working memory
2. **Rule Matching**: Experta engine matches rules against declared facts
3. **Forward Chaining**: Rules fire automatically when conditions are met
4. **Sequential Processing**: Tax calculations cascade in proper order
5. **Result Extraction**: Final eligibility and cost breakdown returned

---

## ❌ The Problem

Importing vehicles into Sri Lanka has become increasingly complex and challenging due to several factors:

### 1. **Post-2025 Import Ban**
- Private individuals are **no longer allowed** to import vehicles
- Only registered importers and eligible returning expats can proceed
- Sudden policy change created confusion and uncertainty

### 2. **Complex Multi-Tier Tax Structure**
The tax calculation involves **8+ sequential taxes and levies**:
- Customs Import Duty (CID) - varies by vehicle type
- Surcharge on CID (20%)
- Ports and Airport Levy (PAL) (10%)
- Excise Duty - varies by fuel type and engine capacity
- Luxury Tax - for vehicles above USD 50,000
- Value Added Tax (VAT) (18%)
- Social Security Contribution Levy (SSCL) (2.5%)

Each tax is calculated on a **cumulative basis**, making manual calculation error-prone.

### 3. **Strict Eligibility Criteria**
- **Vehicle Age Limits**: Different limits for different vehicle types (3-10 years)
- **Fuel Type Restrictions**: Different excise rates for petrol, diesel, electric, hybrid
- **Engine Capacity Tiers**: Excise duty increases with engine size
- **Importer Type Validation**: Must verify authorization status

### 4. **Expat Concession Complexity**
Returning expats can get duty discounts if they meet:
- Minimum 4 years employment abroad
- Minimum USD 40,000 remittance
- 50% discount on duties (with caps)

Calculating eligibility and discount amounts requires specialized knowledge.

### 5. **Lack of Transparency**
- No centralized government tool for cost estimation
- Importers discover true costs only at customs clearance
- Risk of financial loss due to miscalculation
- Difficulty comparing import vs. local purchase options

### 6. **Dynamic Exchange Rates**
- USD to LKR conversion adds another variable
- Fixed rate (303.95 LKR/USD) used for consistency in calculations

**Pain Points:**
- ❌ No accessible tool for accurate cost estimation
- ❌ Manual calculation of 8+ interdependent taxes
- ❌ Uncertainty about eligibility before commitment
- ❌ Risk of incorrect import decisions costing thousands
- ❌ Limited understanding of tax structure and policies

---

## ✅ The Solution

The **Vehicle Import Advisor Expert System** addresses these challenges through:

### 1. **Rule-Based Inference Engine (Experta)**
- Implements Sri Lankan vehicle import regulations as **declarative rules**
- Uses **forward-chaining logic** to automatically determine eligibility
- Performs **sequential tax calculations** in the correct dependency order
- Applies expat concessions automatically when eligible
- Separates knowledge (tax rates) from logic (inference)

**Example Rule Flow:**
```python
@Rule(Fact(vehicle_age_eligible=True), 
      VehicleImportFact(importer_type="returning_expat"))
def check_returning_expat(self, emp_years, remittance):
    if emp_years >= 4 and remittance >= 40000:
        self.declare(Fact(expat_concession_eligible=True))
```

### 2. **Structured Form Interface** (`app.py`)
- Clean, intuitive Streamlit web UI
- Form-based data entry with validation
- Real-time eligibility feedback
- Step-by-step tax breakdown with formulas
- Visual cost comparison (CIF vs. landed cost)

**Features:**
- Dropdown selections for vehicle/fuel types
- Date picker with age limit enforcement
- Automatic CIF value calculation
- Currency display in both LKR and USD
- Responsive layout for all screen sizes

### 3. **Comprehensive Tax Calculation Pipeline**
The system calculates taxes in the exact sequence required:

1. ✅ **Vehicle Age Validation** - Checks against type-specific limits
2. ✅ **Importer Eligibility** - Validates authorization status
3. ✅ **Expat Concession Check** - Verifies employment and remittance
4. ✅ **CIF Conversion** - USD to LKR at fixed rate
5. ✅ **Customs Import Duty** - With expat discount if applicable
6. ✅ **Surcharge on CID** - 20% of CID amount
7. ✅ **Ports and Airport Levy** - 10% of CIF value
8. ✅ **Excise Duty** - Fuel and capacity-based tiered rates
9. ✅ **Luxury Tax** - For vehicles above USD 50,000
10. ✅ **VAT** - 18% of cumulative value
11. ✅ **SSCL** - 2.5% of cumulative value
12. ✅ **Final Landed Cost** - Complete import expense

### 4. **Transparency & Education**
Every calculation is explained:
- Formula displayed for each tax
- Reasoning for eligibility decisions
- Warnings for restrictions
- Reference tables for all rates
- Tax percentage relative to CIF value

**Example Output:**
```
Step: Customs Import Duty (CID)
Description: CID at 65% (after expat concession)
Value: LKR 2,173,242.50
Formula: 6,686,900.00 × 0.65 × 0.5
```

### 5. **Configurable Knowledge Base** (`config.py`)
All tax rates and regulations stored separately:
```python
TAX_RATES = {
    "CID": {"motor_cars": 0.65, ...},
    "EXCISE": {"petrol": {"ranges": [...]}, ...},
    "VAT": 0.18,
    ...
}
```

Easy to update when regulations change without modifying code.

---

## ⭐ Key Features

### Core Functionality
- ✨ **Eligibility Validation**: Comprehensive checks for age limits, importer type, and expat qualifications
- 💰 **Complete Tax Calculation**: Sequential calculation of all 8 applicable taxes and levies
- 🎁 **Expat Concessions**: Automatic 50% duty discount for eligible returning expats
- 📊 **Detailed Breakdown**: Step-by-step calculations with formulas and explanations
- 💱 **Multi-Currency Display**: Results shown in both LKR and USD
- 📈 **Cost Comparison**: Visual comparison of CIF value vs. total landed cost

### Supported Vehicle Types
- 🚗 **Passenger Cars** (Motor Cars)
- 🚙 **Sports Utility Vehicles** (SUVs/Jeeps)
- 🛻 **Pickup Trucks** (Single/Double Cabs)
- 🚐 **Dual Purpose Vehicles** (Vans)
- 🏍️ **Motor Bikes**
- 🚌 **Buses** (10-12 and 13-24 passengers)
- 🚜 **Agricultural Tractors**

### Supported Fuel Types
- ⛽ **Petrol/Gasoline** - Tiered excise rates by engine cc
- 🛢️ **Diesel** - Separate excise schedule
- ⚡ **Electric** - kW-based calculations with lower rates
- 🔋 **Hybrid** - Special hybrid excise rates

### Importer Categories
- 👤 **Private Individuals** - Currently restricted (post-2025 ban with clear notification)
- 🏢 **Registered Importers** - Authorized commercial importers
- ✈️ **Returning Expats** - With automatic concession eligibility checking

### Technical Features
- 🔧 **Experta Rule Engine**: Declarative forward-chaining inference
- 📱 **Responsive UI**: Clean Streamlit interface for all devices
- 🔒 **Input Validation**: Type checking, range enforcement, date limits
- 📊 **Pandas Integration**: Tabular display of tax breakdowns
- 🎨 **Custom CSS Styling**: Professional UI with color-coded results
- 💾 **Session State**: Maintains calculation state across interactions

### User Experience
- ⚡ **Fast Calculations**: Instant results upon form submission
- 🎯 **Smart Defaults**: Pre-filled values based on selections
- 📋 **Tax Reference Tab**: Complete rate tables and regulations
- ⚠️ **Clear Warnings**: Immediate feedback on restrictions
- ✅ **Visual Status**: Color-coded eligibility indicators
- 📖 **Educational**: Formula display helps users understand costs

---

## 📦 Installation & Setup

### Prerequisites
- **Python 3.8 or higher**
- **pip** (Python package manager)
- **Internet connection** (for initial setup)

### Step-by-Step Installation

#### 1. **Clone or Download the Repository**
```bash
git clone <repository-url>
cd ES
```

Or download and extract the ZIP file to `c:\Users\Admin\Desktop\ES`

#### 2. **Create a Virtual Environment** (Recommended)
```powershell
python -m venv venv
```

This creates an isolated Python environment for the project.

#### 3. **Activate the Virtual Environment**

**Windows (PowerShell):**
```powershell
.\venv\Scripts\Activate.ps1
```

**Windows (Command Prompt):**
```cmd
venv\Scripts\activate.bat
```

**Mac/Linux:**
```bash
source venv/bin/activate
```

You should see `(venv)` prefix in your terminal.

#### 4. **Install Dependencies**
```bash
pip install -r requirements.txt
```

This installs:
- `streamlit==1.29.0` - Web UI framework
- `pandas==2.1.4` - Data manipulation
- `python-dateutil==2.8.2` - Date handling
- `openai>=1.0.0` - AI chat interface (optional)
- `experta` - Expert system rule engine

#### 5. **Verify Installation**
```bash
pip list
```

Confirm all packages are installed correctly.

---

## 🚀 How to Run

### Main Application (Form Interface)

**Recommended for most users - structured data entry**

```bash
streamlit run app.py
```

**Features:**
- Form-based vehicle details entry
- Dropdown selections for all options
- Real-time CIF value calculation
- Automatic age limit validation
- Immediate eligibility assessment
- Complete tax breakdown with formulas
- Visual cost comparisons

**Access at:** `http://localhost:8501`

**Usage Flow:**
1. Configure exchange rate (fixed at 303.95)
2. Select vehicle type and fuel type
3. Enter engine capacity (cc or kW)
4. Input CIF components (cost, insurance, freight)
5. Select manufacture date
6. Choose importer type
7. Fill expat details if applicable
8. Click "Calculate Import Cost"
9. Review eligibility and cost breakdown

---

### Alternative Interfaces (If Available)

#### Home Page (Navigation Hub)
```bash
streamlit run home.py
```

Access at: `http://localhost:8501`

#### AI Chat Interface (Conversational)
```bash
streamlit run chat_interface.py
```

Access at: `http://localhost:8501`

---

### Running on Different Ports

If you want to run multiple interfaces simultaneously:

**Terminal 1 (Main App):**
```bash
streamlit run app.py
```

**Terminal 2 (Home Page):**
```bash
streamlit run home.py --server.port 8502
```

**Terminal 3 (Chat Interface):**
```bash
streamlit run chat_interface.py --server.port 8503
```

---

### Stopping the Application

Press `Ctrl + C` in the terminal to stop the Streamlit server.

To deactivate the virtual environment:
```bash
deactivate
```

---

## 📊 Usage Example

### Sample Input:
```
Vehicle Type: Motor Cars
Fuel Type: Petrol
Engine Capacity: 1500 cc
Cost: $20,000
Insurance: $500
Freight: $1,500
CIF Value: $22,000
Manufacture Date: January 15, 2023
Importer Type: Registered Importer
Exchange Rate: 303.95 LKR/USD
```

### Sample Output:
```
✅ ELIGIBLE FOR IMPORT

Eligibility Reasons:
✓ Vehicle age (1 years) is within the allowed limit (3 years)
✓ Registered importers are permitted to import vehicles

Cost Breakdown:
┌─────────────────────────────────────┬──────────────────┐
│ Step                                │ Value (LKR)      │
├─────────────────────────────────────┼──────────────────┤
│ Base Value - CIF Value in USD       │ 6,686,900.00     │
│ Customs Import Duty (CID) at 65%    │ 4,346,485.00     │
│ Surcharge on CID at 20%             │ 869,297.00       │
│ Ports and Airport Levy at 10%       │ 668,690.00       │
│ Excise Duty at 75% (petrol, 1500cc) │ 8,274,937.50     │
│ Luxury Tax                          │ 0.00             │
│ VAT at 18%                          │ 3,872,556.45     │
│ SSCL at 2.5%                        │ 592,991.41       │
├─────────────────────────────────────┼──────────────────┤
│ FINAL LANDED COST                   │ 25,311,857.36    │
└─────────────────────────────────────┴──────────────────┘

TOTAL LANDED COST: LKR 25,311,857.36
≈ $83,268.66 USD

Tax Percentage: 278.5% of CIF value
```

---

## 📁 Project Structure

```
ES/
├── app.py                          # Main Streamlit form interface
├── home.py                         # Navigation hub (placeholder)
├── chat_interface.py               # AI chat interface (if available)
├── rules_engine.py                 # Expert system facade
├── Inference_engine.py             # Experta inference engine
├── config.py                       # Tax rates and regulations
├── requirements.txt                # Python dependencies
├── README.md                       # This file
├── EXPERTA_MIGRATION_GUIDE.md     # Technical implementation details
├── NAVIGATION_GUIDE.md            # Interface comparison guide
├── .gitignore                     # Git ignore rules
├── venv/                          # Virtual environment (gitignored)
└── __pycache__/                   # Python cache (gitignored)
```

---

## 🛠️ Configuration

Tax rates and regulations can be updated in `config.py`:

```python
# Example: Update VAT rate
TAX_RATES = {
    "VAT": 0.20,  # Changed from 18% to 20%
}

# Example: Update vehicle age limit
VEHICLE_AGE_LIMITS = {
    "motor_cars": 5,  # Changed from 3 to 5 years
}
```

No code changes needed - the inference engine automatically uses updated values.

---

## ⚠️ Disclaimer

**Important Notice:**

This tool is for **estimation purposes only**. Official calculations should always be verified with:
- **Sri Lanka Customs**
- **Ministry of Finance**
- **Authorized vehicle importers**
- **Relevant government authorities**

Tax rates and regulations are subject to change. Always check for the latest:
- Gazette notifications
- Official circulars
- Central Bank exchange rates
- Import policy updates

---

## 📄 License

This project is provided as-is for educational and estimation purposes.

---

## 🤝 Contributing

Contributions are welcome! Areas for improvement:
- Updated tax rates from latest gazettes
- Additional vehicle types
- Bug fixes
- Documentation improvements
- UI/UX enhancements

---

## 📞 Support

For issues or questions:
- Check the Tax Rate Reference tab in the app
- Review `EXPERTA_MIGRATION_GUIDE.md` for technical details
- Verify all input values are within valid ranges
- Ensure Python 3.8+ and all dependencies are installed

---

**Built with ❤️ for Sri Lankan vehicle importers**

*Last Updated: November 2025*

---

## 🎉 Quick Start Summary

```bash
# 1. Clone repository
git clone <repository-url>
cd ES

# 2. Create and activate virtual environment
python -m venv venv
.\venv\Scripts\Activate.ps1  # Windows PowerShell

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run application
streamlit run app.py

# 5. Open browser at http://localhost:8501
```

🚀 **Ready to calculate your vehicle import costs!**
