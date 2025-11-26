"""
Configuration file for tax rates, thresholds, and policy parameters
"""

# Tax Rates (as percentages or decimals)
TAX_RATES = {
    # Customs Import Duty (CID) - based on vehicle type
    "CID": {
        "motor_cars": 0.65,  # 65%
        "sports_utility_vehicles": 0.65,
        "motor_bikes": 0.50,
        "dual_purpose_vehicles": 0.65,
        "single_double_cabs": 0.50,
        "buses_10_12_passengers": 0.45,
        "buses_13_24_passengers": 0.45,
        "agricultural_tractors": 0.30,
    },
    # Surcharge on CID
    "SURCHARGE_CID": 0.20,  # 20% on CID
    # Ports and Airport Levy (PAL)
    "PAL": 0.10,  # 10% on CIF
    # Excise Duty - Complex calculation based on engine capacity/power and fuel type
    "EXCISE": {
        "petrol": {
            "ranges": [
                {"max_cc": 1000, "rate": 0.50},
                {"max_cc": 1500, "rate": 0.75},
                {"max_cc": 2000, "rate": 1.00},
                {"max_cc": 2500, "rate": 1.50},
                {"max_cc": 3500, "rate": 2.00},
                {"max_cc": float("inf"), "rate": 3.00},
            ]
        },
        "diesel": {
            "ranges": [
                {"max_cc": 1500, "rate": 0.60},
                {"max_cc": 2000, "rate": 0.85},
                {"max_cc": 2500, "rate": 1.20},
                {"max_cc": 3500, "rate": 1.80},
                {"max_cc": float("inf"), "rate": 2.50},
            ]
        },
        "electric": {
            "ranges": [
                {"max_kw": 75, "rate": 0.10},
                {"max_kw": 150, "rate": 0.30},
                {"max_kw": 200, "rate": 0.50},
                {"max_kw": float("inf"), "rate": 0.75},
            ]
        },
        "hybrid": {
            "ranges": [
                {"max_cc": 1500, "rate": 0.40},
                {"max_cc": 2000, "rate": 0.60},
                {"max_cc": 2500, "rate": 0.90},
                {"max_cc": float("inf"), "rate": 1.20},
            ]
        },
    },
    # Luxury Tax (applicable on high-value vehicles)
    "LUXURY_TAX": {
        "threshold_usd": 50000,
        "rate": 0.30,  # 30% on value above threshold
    },
    # VAT
    "VAT": 0.18,  # 18%
    # Social Security Contribution Levy (SSCL)
    "SSCL": 0.025,  # 2.5%
}

# Vehicle Age Limits (in years)
VEHICLE_AGE_LIMITS = {
    "motor_cars": 3,
    "sports_utility_vehicles": 3,
    "motor_bikes": 3,
    "dual_purpose_vehicles": 4,
    "single_double_cabs": 4,
    "buses_10_12_passengers": 3,
    "buses_13_24_passengers": 5,
    "agricultural_tractors": 10,
}

# Expat Concessions
EXPAT_CONCESSIONS = {
    "min_employment_years": 4,
    "min_remittance_usd": 40000,
    "duty_discount": 0.50,  # 50% discount on duties
    "max_benefit_usd": 50000,  # Maximum benefit cap
}

# Default Exchange Rate (fixed)
DEFAULT_EXCHANGE_RATE_LKR = 303.95

# Importer Types
IMPORTER_TYPES = ["private_individual", "registered_importer", "returning_expat"]

# Vehicle Types
VEHICLE_TYPES = [
    "motor_cars",
    "sports_utility_vehicles",
    "motor_bikes",
    "dual_purpose_vehicles",
    "single_double_cabs",
    "buses_10_12_passengers",
    "buses_13_24_passengers",
    "agricultural_tractors",
]

# Fuel Types
FUEL_TYPES = ["petrol", "diesel", "electric", "hybrid"]

# Vehicle Type to Fuel Type Mapping
VEHICLE_FUEL_MAPPING = {
    "motor_cars": ["petrol", "diesel", "electric", "hybrid"],
    "sports_utility_vehicles": ["petrol", "diesel", "electric", "hybrid"],
    "motor_bikes": [
        "petrol",
        "electric",
    ],  # Bikes don't typically have diesel or hybrid
    "dual_purpose_vehicles": ["petrol", "diesel", "electric", "hybrid"],
    "single_double_cabs": ["petrol", "diesel", "electric", "hybrid"],
    "buses_10_12_passengers": ["petrol", "diesel", "electric"],  # Buses rarely hybrid
    "buses_13_24_passengers": [
        "diesel",
        "electric",
    ],  # Larger buses typically diesel or electric
    "agricultural_tractors": ["diesel"],  # Tractors are predominantly diesel
}
