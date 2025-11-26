# Vehicle Import Advisor Expert System 🚗

An intelligent expert system to guide users through the complex process of importing vehicles into Sri Lanka post-2025 import ban. Built with Python ExperTa (rule engine) and Streamlit (UI).

## 🎯 Features

### Core Functionality
- **Eligibility Validation**: Checks vehicle age limits, importer type restrictions, and expat qualifications
- **Comprehensive Tax Calculation**: Sequential calculation of all applicable taxes and levies:
  - Customs Import Duty (CID)
  - Surcharge on CID
  - Ports and Airport Levy (PAL)
  - Excise Duty (fuel and capacity-based)
  - Luxury Tax (for high-value vehicles)
  - VAT (Value Added Tax)
  - Social Security Contribution Levy (SSCL)
- **Expat Concessions**: Automatic application of duty discounts for eligible returning expats
- **Real-time Cost Breakdown**: Step-by-step calculation with formulas
- **Final Landed Cost**: Complete price in LKR and USD

### Vehicle Types Supported
- Passenger Cars
- SUVs
- Pickup Trucks
- Dual Purpose Vehicles

### Fuel Types Supported
- Petrol/Gasoline
- Diesel
- Electric (with kW-based calculations)
- Hybrid

### Importer Categories
- Private Individuals (currently restricted)
- Registered Importers
- Returning Expats (with concession eligibility)

## 🛠️ Technology Stack

- **Backend**: Python 3.8+
- **Rule Engine**: ExperTa (expert system framework)
- **Frontend**: Streamlit (interactive web UI)
- **Data Processing**: Pandas
- **Date Handling**: python-dateutil

## 📦 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Setup Instructions

1. **Clone or download the project**
   ```bash
   cd "c:\Users\Admin\Desktop\New folder"
   ```

2. **Create a virtual environment (recommended)**
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

3. **Install dependencies**
   ```powershell
   pip install -r requirements.txt
   ```

## 🚀 Running the Application

1. **Start the Streamlit app**
   ```powershell
   streamlit run app.py
   ```

2. **Access the application**
   - The app will automatically open in your default browser
   - Default URL: `http://localhost:8501`

## 📖 Usage Guide

### 1. Configure Exchange Rate
- Set the current USD to LKR exchange rate in the sidebar
- Default: 325 LKR per USD (configurable)

### 2. Enter Vehicle Details
- **Vehicle Type**: Select from passenger car, SUV, pickup truck, or dual purpose
- **Fuel Type**: Choose petrol, diesel, electric, or hybrid
- **CIF Value**: Enter the Cost, Insurance, and Freight value in USD
- **Engine Capacity**: 
  - For electric: Motor power in kW
  - For others: Engine displacement in cc
- **Date of Manufacture**: Select the manufacturing date

### 3. Specify Importer Details
- **Importer Type**: Choose your category
  - Private Individual (note: currently restricted)
  - Registered Importer
  - Returning Expat

- **For Expats**: Additional fields appear
  - Employment Period (years)
  - Total Remittance (USD)

### 4. Calculate
- Click "Calculate Import Cost"
- View eligibility assessment
- Review detailed cost breakdown
- See final landed cost

### 5. Reference Information
- Switch to "Tax Rate Reference" tab
- View all current tax rates
- Check age limits and regulations
- Review expat concession criteria

## 📊 Example Calculation

**Input:**
- Vehicle: Passenger Car
- Fuel: Petrol
- Engine: 1500 cc
- CIF Value: $25,000
- Manufacture Date: 2020
- Importer: Registered Importer
- Exchange Rate: 325 LKR/USD

**Output:**
- Eligibility: ✓ Eligible
- Total Landed Cost: ~LKR 19,000,000+ (varies by exact rates)
- Tax Percentage: ~135%+ of CIF value

## 🔧 Configuration

Edit `config.py` to adjust:
- Tax rates and thresholds
- Vehicle age limits
- Expat concession parameters
- Default exchange rate
- Luxury tax threshold

## 📁 Project Structure

```
Vehicle-Import-Advisor/
├── app.py                  # Streamlit UI application
├── rules_engine.py         # ExperTa rule engine
├── config.py              # Configuration and tax rates
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## 🎓 How the Expert System Works

### Rule-Based Inference
The system uses forward chaining inference with ExperTa:

1. **Fact Declaration**: User inputs are declared as facts
2. **Rule Matching**: Rules are matched against facts
3. **Rule Firing**: Matched rules execute sequentially
4. **Fact Updates**: New facts are declared based on calculations
5. **Cascade Processing**: Each tax calculation triggers the next

### Calculation Sequence
1. Vehicle age validation
2. Importer eligibility check
3. Expat concession validation (if applicable)
4. CIF value conversion to LKR
5. Customs Import Duty (with expat discount if eligible)
6. Surcharge on CID
7. Ports and Airport Levy
8. Excise Duty (fuel and capacity-based)
9. Luxury Tax (if applicable)
10. VAT on cumulative value
11. SSCL on cumulative value
12. Final cost totaling

## 🚧 Current Limitations (MVP)

- Tax rates are static (not auto-updated from gazette)
- No PDF export of cost breakdown
- Limited to passenger vehicles (no motorcycles, buses, etc.)
- No advanced expat scenarios (multiple vehicles, etc.)
- No historical rate comparison

## 🔮 Future Enhancements

1. **Real-time Data Integration**
   - Auto-fetch exchange rates from Central Bank
   - Gazette notification scraping for tax updates
   - API integration for regulation changes

2. **Advanced Features**
   - PDF/Excel export of calculations
   - Historical cost comparison
   - Multiple vehicle comparison
   - Installment payment calculator
   - Insurance cost estimation

3. **Extended Coverage**
   - Motorcycles and three-wheelers
   - Buses and commercial vehicles
   - Used vs. brand new distinctions
   - Special purpose vehicles

4. **User Experience**
   - User account system
   - Saved calculations
   - Email notifications for rate changes
   - Mobile-responsive design improvements

## 📜 Regulations & Compliance

This system implements calculations based on:
- Sri Lankan Customs ordinances
- Ministry of Finance circulars
- Central Bank exchange rate guidelines
- Excise Department notifications
- Post-2025 import ban regulations

**Disclaimer**: This tool is for estimation purposes. Official calculations should be verified with Sri Lanka Customs and relevant authorities.

## 🤝 Contributing

This is an MVP (Minimum Viable Product). Contributions welcome for:
- Updated tax rates
- Bug fixes
- New features
- Documentation improvements

## 📞 Support

For issues or questions:
- Check tax rate reference in the app
- Review this README
- Verify input values are within valid ranges

## 📄 License

This project is provided as-is for educational and estimation purposes.

## 🏗️ Technical Notes

### ExperTa Rules
- Rules use declarative pattern matching
- Forward chaining inference engine
- Fact-based state management
- Sequential rule firing for tax cascade

### Streamlit UI
- Real-time reactive updates
- Session state management
- Custom CSS styling
- Responsive layout

### Data Validation
- Input range checking
- Type validation
- Date range enforcement
- Calculation verification

---

**Built with ❤️ for Sri Lankan vehicle importers**

*Last Updated: November 2025*
