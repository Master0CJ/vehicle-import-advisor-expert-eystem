"""
Expert System Rules Engine for Vehicle Import Advisory
Uses Experta library for rule-based reasoning with forward-chaining inference
"""

from datetime import datetime
from typing import Any, Dict

from Inference_engine import VehicleImportFact, VehicleImportInferenceEngine


class VehicleImportAdvisor:
    """
    Expert System for Vehicle Import Advisory
    This class provides a clean interface to the Experta-based inference engine
    """

    def __init__(self):
        self.engine = None
        self.results = {
            "eligible": False,
            "reasons": [],
            "calculations": [],
            "total_cost_lkr": 0,
            "breakdown": {},
            "warnings": [],
        }

    def analyze_import(
        self,
        vehicle_type: str,
        fuel_type: str,
        engine_capacity: float,
        cif_value_usd: float,
        manufacture_date: datetime,
        importer_type: str,
        exchange_rate_lkr: float,
        expat_employment_years: float = 0,
        expat_remittance_usd: float = 0,
    ) -> Dict[str, Any]:
        """
        Main method to analyze vehicle import using Experta inference engine

        Args:
            vehicle_type: Type of vehicle (e.g., 'motor_cars', 'sports_utility_vehicles')
            fuel_type: Fuel type (e.g., 'petrol', 'diesel', 'electric', 'hybrid')
            engine_capacity: Engine capacity in cc or motor power in kW
            cif_value_usd: CIF value in USD
            manufacture_date: Date of manufacture
            importer_type: Type of importer ('private_individual', 'registered_importer', 'returning_expat')
            exchange_rate_lkr: Exchange rate from USD to LKR
            expat_employment_years: Years of employment abroad (for expats)
            expat_remittance_usd: Total remittance in USD (for expats)

        Returns:
            Dictionary containing eligibility status, reasons, calculations, and total cost
        """
        # Create new inference engine instance
        self.engine = VehicleImportInferenceEngine()

        # Reset the engine
        self.engine.reset()

        # Declare the vehicle import fact with all relevant data
        self.engine.declare(
            VehicleImportFact(
                vehicle_type=vehicle_type,
                fuel_type=fuel_type,
                engine_capacity=engine_capacity,
                cif_value_usd=cif_value_usd,
                manufacture_date=manufacture_date,
                importer_type=importer_type,
                exchange_rate_lkr=exchange_rate_lkr,
                expat_employment_years=expat_employment_years,
                expat_remittance_usd=expat_remittance_usd,
            )
        )

        # Run the inference engine (forward-chaining)
        self.engine.run()

        # Get results from the engine
        self.results = self.engine.get_results()

        return self.results

    def get_results(self) -> Dict[str, Any]:
        """Return the results of the expert system analysis"""
        return self.results


# Backward compatibility - create a simple class that mimics the old interface
class VehicleImport:
    """Simple data container for vehicle import details"""

    def __init__(self, **kwargs):
        for key, value in kwargs.items():
            setattr(self, key, value)
