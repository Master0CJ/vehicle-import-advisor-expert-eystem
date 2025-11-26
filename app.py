"""
Streamlit UI for Vehicle Import Advisor Expert System
"""

from datetime import date, datetime

import pandas as pd
import streamlit as st

import config
from rules_engine import VehicleImportAdvisor

# Page configuration
st.set_page_config(
    page_title="Vehicle Import Advisor - Sri Lanka",
    page_icon="🚗",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom CSS
st.markdown(
    """
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #666;
        text-align: center;
        margin-bottom: 2rem;
    }
    .success-box {
        padding: 1rem;
        border-radius: 0.5rem;
        background-color: #d4edda;
        border: 1px solid #c3e6cb;
        color: #155724;
        margin: 1rem 0;
    }
    .error-box {
        padding: 1rem;
        border-radius: 0.5rem;
        background-color: #f8d7da;
        border: 1px solid #f5c6cb;
        color: #721c24;
        margin: 1rem 0;
    }
    .warning-box {
        padding: 1rem;
        border-radius: 0.5rem;
        background-color: #fff3cd;
        border: 1px solid #ffeaa7;
        color: #856404;
        margin: 1rem 0;
    }
    .info-box {
        padding: 1rem;
        border-radius: 0.5rem;
        background-color: #d1ecf1;
        border: 1px solid #bee5eb;
        color: #0c5460;
        margin: 1rem 0;
    }
    .cost-breakdown {
        font-size: 0.9rem;
    }
    .final-cost {
        font-size: 2rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin: 1rem 0;
    }
    </style>
""",
    unsafe_allow_html=True,
)


def main():
    """Main application function"""

    # Header
    st.markdown(
        '<div class="main-header">🚗 Vehicle Import Advisor</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="sub-header">Expert System for Sri Lanka Vehicle Import Cost Calculation (Post-2025)</div>',
        unsafe_allow_html=True,
    )

    # Sidebar for configuration
    with st.sidebar:
        st.header("⚙️ Configuration")

        # Exchange rate (display only)
        st.markdown("**Exchange Rate (USD to LKR)**")
        st.info("**303.95 Sri Lankan Rupee**")

        st.divider()

        st.markdown("### About")
        st.markdown("""
        This expert system calculates the total landed cost of importing 
        vehicles into Sri Lanka based on current regulations, tax rates, 
        and eligibility criteria.
        
        **Version:** 1.0 (MVP)
        """)

    # Main content
    tab1, tab2 = st.tabs(["📝 Calculate Import Cost", "📊 Tax Rate Reference"])

    with tab1:
        calculate_import_cost()

    with tab2:
        show_tax_reference()


def calculate_import_cost():
    """Main calculation interface"""

    # Hardcoded exchange rate
    exchange_rate = 303.95

    st.markdown("### Vehicle Details")

    col1, col2, col3 = st.columns(3)

    # Vehicle type descriptions
    vehicle_descriptions = {
        "motor_cars": "Motor Cars",
        "sports_utility_vehicles": "Sports Utility Vehicles (Jeeps)",
        "motor_bikes": "Motor Bikes",
        "dual_purpose_vehicles": "Dual Purpose Vehicles (Vans)",
        "single_double_cabs": "Single/Double Cabs",
        "buses_10_12_passengers": "Buses (10-12 passengers)",
        "buses_13_24_passengers": "Buses (13-24 passengers)",
        "agricultural_tractors": "Agricultural Tractors",
    }

    with col1:
        vehicle_type = st.selectbox(
            "Vehicle Type",
            options=config.VEHICLE_TYPES,
            format_func=lambda x: vehicle_descriptions.get(
                x, x.replace("_", " ").title()
            ),
            help="Select the type of vehicle",
        )

        # Show age limit for selected vehicle type
        age_limit = config.VEHICLE_AGE_LIMITS.get(vehicle_type, 0)
        st.info(f"**Age Limit: {age_limit} Years**")

        # Get available fuel types for selected vehicle
        available_fuel_types = config.VEHICLE_FUEL_MAPPING.get(
            vehicle_type, config.FUEL_TYPES
        )

        fuel_type = st.selectbox(
            "Fuel Type",
            options=available_fuel_types,
            format_func=lambda x: x.title(),
            help="Select the fuel type",
        )

        # Engine capacity/power input based on fuel type
        if fuel_type == "electric":
            engine_capacity = st.number_input(
                "Motor Power (kW)",
                min_value=10.0,
                max_value=500.0,
                value=None,
                step=10.0,
                help="Electric motor power in kilowatts",
            )
        else:
            engine_capacity = st.number_input(
                "Engine Capacity (cc)",
                min_value=500.0,
                max_value=8000.0,
                value=None,
                step=100.0,
                help="Engine displacement in cubic centimeters",
            )

    with col2:
        st.markdown("**CIF Value Components (USD)**")

        cost = st.number_input(
            "Cost",
            min_value=0.0,
            max_value=500000.0,
            value=None,
            step=100.0,
            help="Vehicle purchase cost in USD",
        )

        insurance = st.number_input(
            "Insurance",
            min_value=0.0,
            max_value=10000.0,
            value=None,
            step=50.0,
            help="Insurance cost for shipping in USD",
        )

        freight = st.number_input(
            "Freight",
            min_value=0.0,
            max_value=20000.0,
            value=None,
            step=100.0,
            help="Shipping/freight cost in USD",
        )

        # Calculate CIF value automatically
        cost_val = cost if cost is not None else 0
        insurance_val = insurance if insurance is not None else 0
        freight_val = freight if freight is not None else 0
        cif_value = cost_val + insurance_val + freight_val

        if cif_value > 0:
            st.info(f"**Total CIF Value: ${cif_value:,.2f} USD**")
        else:
            st.info(
                "**Total CIF Value: Enter Cost, Insurance, and Freight values above**"
            )

    with col3:
        # Calculate minimum date based on vehicle age limit
        age_limit = config.VEHICLE_AGE_LIMITS.get(vehicle_type, 3)
        current_year = date.today().year
        min_manufacture_year = current_year - age_limit
        min_date = date(min_manufacture_year, 1, 1)

        manufacture_date = st.date_input(
            "Date of Manufacture",
            min_value=min_date,
            max_value=date.today(),
            value=None,
            help=f"Vehicle must be manufactured within {age_limit} years ({min_manufacture_year} or later)",
        )

    st.divider()

    st.markdown("### Importer Details")

    col1, col2 = st.columns([1, 2])

    with col1:
        importer_type = st.selectbox(
            "Importer Type",
            options=config.IMPORTER_TYPES,
            format_func=lambda x: x.replace("_", " ").title(),
            help="Select your importer category",
        )

    # Show eligibility assessment for Private Individual
    if importer_type == "private_individual":
        st.error("⚠️ **IMPORT RESTRICTION NOTICE**")
        st.markdown("""
        **Current Status: NOT ELIGIBLE**
        
        Private individuals are currently **NOT ELIGIBLE** to import vehicles into Sri Lanka due to the **post-2025 import ban** that's in effect.
        
        **📋 Eligibility Assessment for Private Individuals:**
        
        **If you're a private individual wanting to import:**
        1. **Use Registered Importer**: Work through an authorized importing company
        2. **Monitor Regulations**: Policies may change in the future
        """)
        st.info(
            "💡 Consider selecting 'Registered Importer' if you plan to work through an authorized company, or 'Returning Expat' if you qualify for expat concessions."
        )

    # Expat-specific fields
    expat_employment_years = 0
    expat_remittance_usd = 0

    if importer_type == "returning_expat":
        with col2:
            st.markdown("")  # Add line break before heading
            st.markdown("#### Expat Concession Details")

        col3, col4 = st.columns(2)

        with col3:
            expat_employment_years = st.number_input(
                "Employment Period (Years)",
                min_value=0.0,
                max_value=50.0,
                value=None,
                step=0.5,
                help=f"Minimum {config.EXPAT_CONCESSIONS['min_employment_years']} years required",
            )

        with col4:
            expat_remittance_usd = st.number_input(
                "Total Remittance (USD)",
                min_value=0.0,
                max_value=1000000.0,
                value=None,
                step=5000.0,
                help=f"Minimum ${config.EXPAT_CONCESSIONS['min_remittance_usd']:,.0f} required",
            )

    st.divider()

    # Calculate button - only show if not private individual
    if importer_type != "private_individual":
        if st.button(
            "🔍 Calculate Import Cost", type="primary", use_container_width=True
        ):
            # Validate required inputs
            missing_fields = []

            if engine_capacity is None:
                missing_fields.append("Engine Capacity/Motor Power")
            if cost is None:
                missing_fields.append("Cost")
            if insurance is None:
                missing_fields.append("Insurance")
            if freight is None:
                missing_fields.append("Freight")
            if manufacture_date is None:
                missing_fields.append("Date of Manufacture")

            if missing_fields:
                st.error(
                    f"Please fill in the following required fields: {', '.join(missing_fields)}"
                )
            else:
                # Set default values for optional expat fields
                expat_years = (
                    expat_employment_years if expat_employment_years is not None else 0
                )
                expat_remit = (
                    expat_remittance_usd if expat_remittance_usd is not None else 0
                )

                calculate_and_display_results(
                    vehicle_type=vehicle_type,
                    fuel_type=fuel_type,
                    cif_value=cif_value,
                    engine_capacity=engine_capacity,
                    manufacture_date=datetime.combine(
                        manufacture_date, datetime.min.time()
                    ),
                    importer_type=importer_type,
                    expat_employment_years=expat_years,
                    expat_remittance_usd=expat_remit,
                    exchange_rate=exchange_rate,
                )


def calculate_and_display_results(
    vehicle_type,
    fuel_type,
    cif_value,
    engine_capacity,
    manufacture_date,
    importer_type,
    expat_employment_years,
    expat_remittance_usd,
    exchange_rate,
):
    """Run the expert system and display results"""

    # Initialize the expert system
    engine = VehicleImportAdvisor()

    # Run the expert system
    with st.spinner("Analyzing eligibility and calculating costs..."):
        results = engine.analyze_import(
            vehicle_type=vehicle_type,
            fuel_type=fuel_type,
            engine_capacity=engine_capacity,
            cif_value_usd=cif_value,
            manufacture_date=manufacture_date,
            importer_type=importer_type,
            exchange_rate_lkr=exchange_rate,
            expat_employment_years=expat_employment_years,
            expat_remittance_usd=expat_remittance_usd,
        )

    # Display eligibility status
    st.markdown("### 📋 Eligibility Assessment")

    if results["eligible"]:
        st.markdown(
            '<div class="success-box"><b>✓ ELIGIBLE FOR IMPORT</b></div>',
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            '<div class="error-box"><b>✗ NOT ELIGIBLE FOR IMPORT</b></div>',
            unsafe_allow_html=True,
        )

    # Display reasons
    for reason in results["reasons"]:
        if reason.startswith("✓"):
            st.success(reason)
        elif reason.startswith("✗"):
            st.error(reason)
        else:
            st.info(reason)

    # Display warnings
    for warning in results["warnings"]:
        st.markdown(
            f'<div class="warning-box"><b>⚠️ Warning:</b> {warning}</div>',
            unsafe_allow_html=True,
        )

    # Display cost breakdown if eligible or if calculations were performed
    if results["calculations"]:
        st.divider()
        st.markdown("### 💰 Cost Breakdown")

        # Create DataFrame for better display
        df_calculations = pd.DataFrame(results["calculations"])

        # Format currency
        df_calculations["Value (LKR)"] = df_calculations["value_lkr"].apply(
            lambda x: f"LKR {x:,.2f}" if x >= 0 else f"-LKR {abs(x):,.2f}"
        )

        # Display table
        st.dataframe(
            df_calculations[["step", "description", "Value (LKR)", "formula"]].rename(
                columns={
                    "step": "Step",
                    "description": "Description",
                    "formula": "Formula",
                }
            ),
            use_container_width=True,
            hide_index=True,
        )

        # Display final cost prominently
        if results["total_cost_lkr"] > 0:
            st.divider()
            st.markdown(
                f'<div class="final-cost">Total Landed Cost: LKR {results["total_cost_lkr"]:,.2f}</div>',
                unsafe_allow_html=True,
            )

            # Cost in USD
            cost_usd = results["total_cost_lkr"] / exchange_rate
            st.markdown(
                f'<div style="text-align: center; font-size: 1.2rem; color: #666;">≈ ${cost_usd:,.2f} USD</div>',
                unsafe_allow_html=True,
            )

            # Cost comparison
            st.divider()
            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric(
                    "CIF Value", f"${cif_value:,.2f}", help="Original vehicle cost"
                )

            with col2:
                total_taxes = results["total_cost_lkr"] - (cif_value * exchange_rate)
                st.metric(
                    "Total Taxes & Levies",
                    f"LKR {total_taxes:,.2f}",
                    help="Sum of all duties, taxes, and levies",
                )

            with col3:
                markup_percentage = (total_taxes / (cif_value * exchange_rate)) * 100
                st.metric(
                    "Tax Percentage",
                    f"{markup_percentage:.1f}%",
                    help="Taxes as % of CIF value",
                )


def show_tax_reference():
    """Display tax rate reference information"""

    st.markdown("### 📊 Tax Rates and Regulations Reference")

    st.markdown("#### Customs Import Duty (CID)")
    cid_data = []
    for vtype, rate in config.TAX_RATES["CID"].items():
        cid_data.append(
            {"Vehicle Type": vtype.replace("_", " ").title(), "Rate": f"{rate * 100}%"}
        )
    st.table(pd.DataFrame(cid_data))

    st.markdown("#### Excise Duty Rates")

    for fuel, data in config.TAX_RATES["EXCISE"].items():
        st.markdown(f"**{fuel.title()}**")
        excise_data = []

        key = "max_kw" if fuel == "electric" else "max_cc"
        unit = "kW" if fuel == "electric" else "cc"

        prev_max = 0
        for range_config in data["ranges"]:
            max_val = range_config[key]
            if max_val == float("inf"):
                capacity_range = f"Above {prev_max} {unit}"
            else:
                capacity_range = f"{prev_max} - {max_val} {unit}"

            excise_data.append(
                {
                    "Capacity Range": capacity_range,
                    "Rate": f"{range_config['rate'] * 100}%",
                }
            )
            prev_max = max_val

        st.table(pd.DataFrame(excise_data))

    st.markdown("#### Other Taxes and Levies")
    other_taxes = [
        {
            "Tax/Levy": "Surcharge on CID",
            "Rate": f"{config.TAX_RATES['SURCHARGE_CID'] * 100}%",
            "Base": "CID amount",
        },
        {
            "Tax/Levy": "Ports and Airport Levy (PAL)",
            "Rate": f"{config.TAX_RATES['PAL'] * 100}%",
            "Base": "CIF value",
        },
        {
            "Tax/Levy": "Luxury Tax",
            "Rate": f"{config.TAX_RATES['LUXURY_TAX']['rate'] * 100}%",
            "Base": f"Value above ${config.TAX_RATES['LUXURY_TAX']['threshold_usd']:,}",
        },
        {
            "Tax/Levy": "VAT",
            "Rate": f"{config.TAX_RATES['VAT'] * 100}%",
            "Base": "Cumulative value",
        },
        {
            "Tax/Levy": "SSCL",
            "Rate": f"{config.TAX_RATES['SSCL'] * 100}%",
            "Base": "Cumulative value",
        },
    ]
    st.table(pd.DataFrame(other_taxes))

    st.markdown("#### Vehicle Age Limits")
    age_data = []
    for vtype, limit in config.VEHICLE_AGE_LIMITS.items():
        age_data.append(
            {
                "Vehicle Type": vtype.replace("_", " ").title(),
                "Maximum Age": f"{limit} years",
            }
        )
    st.table(pd.DataFrame(age_data))

    st.markdown("#### Expat Concessions")
    st.info(f"""
    **Eligibility Criteria:**
    - Minimum employment period: {config.EXPAT_CONCESSIONS["min_employment_years"]} years
    - Minimum remittance: ${config.EXPAT_CONCESSIONS["min_remittance_usd"]:,}
    
    **Benefits:**
    - Duty discount: {config.EXPAT_CONCESSIONS["duty_discount"] * 100}%
    - Maximum benefit cap: ${config.EXPAT_CONCESSIONS["max_benefit_usd"]:,}
    """)


if __name__ == "__main__":
    main()
