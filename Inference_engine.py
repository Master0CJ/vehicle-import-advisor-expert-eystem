"""
Inference Engine for Vehicle Import Expert System
Uses Experta library for forward-chaining rule-based reasoning
"""

from datetime import datetime
from typing import Any, Dict

from experta import AS, MATCH, DefFacts, Fact, KnowledgeEngine, Rule

import config


class VehicleImportFact(Fact):
    """Fact class for vehicle import data"""

    pass


class VehicleImportInferenceEngine(KnowledgeEngine):
    """
    Expert System Inference Engine using Experta
    Handles vehicle import eligibility and tax calculations using forward-chaining
    """

    def __init__(self):
        super().__init__()
        self.results = {
            "eligible": False,
            "reasons": [],
            "calculations": [],
            "total_cost_lkr": 0,
            "breakdown": {},
            "warnings": [],
        }
        self.running_total = 0

    @DefFacts()
    def initial_facts(self):
        """Define initial facts"""
        yield Fact(action="start_analysis")

    # ============================================================================
    # ELIGIBILITY RULES
    # ============================================================================

    @Rule(
        Fact(action="start_analysis"),
        AS.vehicle
        << VehicleImportFact(
            vehicle_type=MATCH.vehicle_type,
            manufacture_date=MATCH.manufacture_date,
            fuel_type=MATCH.fuel_type,
        ),
    )
    def check_vehicle_age(self, vehicle, vehicle_type, manufacture_date, fuel_type):
        """Rule: Check if vehicle age meets import requirements"""
        age = self._calculate_vehicle_age(manufacture_date)

        # Determine age limit
        if fuel_type == "electric":
            age_limit = config.VEHICLE_AGE_LIMITS["electric"]
        else:
            age_limit = config.VEHICLE_AGE_LIMITS.get(vehicle_type, 5)

        if age <= age_limit:
            self.results["reasons"].append(
                f"✓ Vehicle age ({age} years) is within the allowed limit ({age_limit} years)"
            )
            self.declare(Fact(vehicle_age_eligible=True, vehicle_age=age))
        else:
            self.results["reasons"].append(
                f"✗ Vehicle age ({age} years) exceeds the allowed limit ({age_limit} years)"
            )
            self.declare(Fact(vehicle_age_eligible=False, vehicle_age=age))

    @Rule(Fact(vehicle_age_eligible=False))
    def reject_due_to_age(self):
        """Rule: Reject import if vehicle age is not eligible"""
        self.results["eligible"] = False
        self.declare(Fact(final_decision="rejected_age"))

    @Rule(
        Fact(vehicle_age_eligible=True),
        AS.vehicle << VehicleImportFact(importer_type="private_individual"),
    )
    def check_private_individual(self, vehicle):
        """Rule: Private individuals cannot import (post-2025 ban)"""
        self.results["reasons"].append(
            "✗ Private individuals are currently not permitted to import vehicles (post-2025 ban)"
        )
        self.results["warnings"].append(
            "Import ban in effect for private individuals. Only registered importers and eligible expats can import."
        )
        self.results["eligible"] = False
        self.declare(Fact(importer_eligible=False))
        self.declare(Fact(final_decision="rejected_importer_type"))

    @Rule(
        Fact(vehicle_age_eligible=True),
        AS.vehicle << VehicleImportFact(importer_type="registered_importer"),
    )
    def check_registered_importer(self, vehicle):
        """Rule: Registered importers are permitted"""
        self.results["reasons"].append(
            "✓ Registered importers are permitted to import vehicles"
        )
        self.results["eligible"] = True
        self.declare(Fact(importer_eligible=True))
        self.declare(Fact(expat_concession_eligible=False))

    @Rule(
        Fact(vehicle_age_eligible=True),
        AS.vehicle
        << VehicleImportFact(
            importer_type="returning_expat",
            expat_employment_years=MATCH.emp_years,
            expat_remittance_usd=MATCH.remittance,
        ),
    )
    def check_returning_expat(self, vehicle, emp_years, remittance):
        """Rule: Check returning expat eligibility and concession"""
        min_years = config.EXPAT_CONCESSIONS["min_employment_years"]
        min_remittance = config.EXPAT_CONCESSIONS["min_remittance_usd"]

        if emp_years >= min_years and remittance >= min_remittance:
            self.results["reasons"].append(
                f"✓ Expat eligible: {emp_years} years employment (minimum {min_years}) "
                f"and ${remittance:,.2f} remittance (minimum ${min_remittance:,.2f})"
            )
            self.results["eligible"] = True
            self.declare(Fact(importer_eligible=True))
            self.declare(Fact(expat_concession_eligible=True))
        else:
            reasons = []
            if emp_years < min_years:
                reasons.append(
                    f"Employment period ({emp_years} years) < minimum ({min_years} years)"
                )
            if remittance < min_remittance:
                reasons.append(
                    f"Remittance (${remittance:,.2f}) < minimum (${min_remittance:,.2f})"
                )

            self.results["reasons"].append(
                f"✗ Expat not eligible: {'; '.join(reasons)}"
            )
            self.results["eligible"] = False
            self.declare(Fact(importer_eligible=False))
            self.declare(Fact(final_decision="rejected_expat_criteria"))

    # ============================================================================
    # TAX CALCULATION RULES
    # ============================================================================

    @Rule(
        Fact(importer_eligible=True),
        AS.vehicle
        << VehicleImportFact(
            cif_value_usd=MATCH.cif_usd, exchange_rate_lkr=MATCH.exchange_rate
        ),
    )
    def calculate_base_value(self, vehicle, cif_usd, exchange_rate):
        """Rule: Calculate CIF value in LKR"""
        cif_lkr = cif_usd * exchange_rate
        self.results["calculations"].append(
            {
                "step": "Base Value",
                "description": "CIF Value in USD",
                "value_usd": cif_usd,
                "value_lkr": cif_lkr,
                "formula": f"${cif_usd:,.2f} × {exchange_rate:.2f}",
            }
        )
        self.running_total = cif_lkr
        self.declare(Fact(cif_lkr=cif_lkr, step_completed="base_value"))

    @Rule(
        Fact(step_completed="base_value"),
        Fact(cif_lkr=MATCH.cif_lkr),
        AS.vehicle << VehicleImportFact(vehicle_type=MATCH.vehicle_type),
        AS.expat << Fact(expat_concession_eligible=MATCH.is_expat),
    )
    def calculate_cid(self, vehicle, expat, cif_lkr, vehicle_type, is_expat):
        """Rule: Calculate Customs Import Duty (CID)"""
        cid_rate = config.TAX_RATES["CID"][vehicle_type]
        cid_amount = cif_lkr * cid_rate

        # Apply expat concession if eligible
        if is_expat:
            discount = config.EXPAT_CONCESSIONS["duty_discount"]
            original_cid = cid_amount
            cid_amount = cid_amount * (1 - discount)

            self.results["calculations"].append(
                {
                    "step": "Customs Import Duty (CID) - Original",
                    "description": f"CID at {cid_rate * 100}%",
                    "value_lkr": original_cid,
                    "formula": f"{cif_lkr:,.2f} × {cid_rate}",
                }
            )

            self.results["calculations"].append(
                {
                    "step": "Expat Concession on CID",
                    "description": f"{discount * 100}% discount",
                    "value_lkr": -(original_cid - cid_amount),
                    "formula": f"{original_cid:,.2f} × {discount}",
                }
            )

        self.results["calculations"].append(
            {
                "step": "Customs Import Duty (CID)",
                "description": f"CID at {cid_rate * 100}%"
                + (" (after expat concession)" if is_expat else ""),
                "value_lkr": cid_amount,
                "formula": f"{cif_lkr:,.2f} × {cid_rate}"
                + (f" × {1 - discount}" if is_expat else ""),
            }
        )

        self.running_total += cid_amount
        self.declare(Fact(cid_amount=cid_amount, step_completed="cid"))

    @Rule(Fact(step_completed="cid"), Fact(cid_amount=MATCH.cid_amount))
    def calculate_surcharge(self, cid_amount):
        """Rule: Calculate Surcharge on CID"""
        surcharge_rate = config.TAX_RATES["SURCHARGE_CID"]
        surcharge_amount = cid_amount * surcharge_rate

        self.results["calculations"].append(
            {
                "step": "Surcharge on CID",
                "description": f"Surcharge at {surcharge_rate * 100}% on CID",
                "value_lkr": surcharge_amount,
                "formula": f"{cid_amount:,.2f} × {surcharge_rate}",
            }
        )

        self.running_total += surcharge_amount
        self.declare(
            Fact(surcharge_amount=surcharge_amount, step_completed="surcharge")
        )

    @Rule(Fact(step_completed="surcharge"), Fact(cif_lkr=MATCH.cif_lkr))
    def calculate_pal(self, cif_lkr):
        """Rule: Calculate Ports and Airport Levy (PAL)"""
        pal_rate = config.TAX_RATES["PAL"]
        pal_amount = cif_lkr * pal_rate

        self.results["calculations"].append(
            {
                "step": "Ports and Airport Levy (PAL)",
                "description": f"PAL at {pal_rate * 100}% on CIF",
                "value_lkr": pal_amount,
                "formula": f"{cif_lkr:,.2f} × {pal_rate}",
            }
        )

        self.running_total += pal_amount
        self.declare(Fact(pal_amount=pal_amount, step_completed="pal"))

    @Rule(
        Fact(step_completed="pal"),
        Fact(cif_lkr=MATCH.cif_lkr),
        Fact(cid_amount=MATCH.cid_amount),
        AS.vehicle
        << VehicleImportFact(fuel_type=MATCH.fuel_type, engine_capacity=MATCH.capacity),
    )
    def calculate_excise(self, vehicle, cif_lkr, cid_amount, fuel_type, capacity):
        """Rule: Calculate Excise Duty"""
        excise_rate = self._get_excise_rate(fuel_type, capacity)
        excise_base = cif_lkr + cid_amount  # CIF + CID
        excise_amount = excise_base * excise_rate

        capacity_unit = "kW" if fuel_type == "electric" else "cc"

        self.results["calculations"].append(
            {
                "step": "Excise Duty",
                "description": f"Excise at {excise_rate * 100}% ({fuel_type}, {capacity} {capacity_unit})",
                "value_lkr": excise_amount,
                "formula": f"({cif_lkr:,.2f} + {cid_amount:,.2f}) × {excise_rate}",
            }
        )

        self.running_total += excise_amount
        self.declare(Fact(excise_amount=excise_amount, step_completed="excise"))

    @Rule(
        Fact(step_completed="excise"),
        AS.vehicle
        << VehicleImportFact(
            cif_value_usd=MATCH.cif_usd, exchange_rate_lkr=MATCH.exchange_rate
        ),
    )
    def calculate_luxury_tax(self, vehicle, cif_usd, exchange_rate):
        """Rule: Calculate Luxury Tax (if applicable)"""
        luxury_threshold = config.TAX_RATES["LUXURY_TAX"]["threshold_usd"]

        if cif_usd > luxury_threshold:
            excess_value_usd = cif_usd - luxury_threshold
            excess_value_lkr = excess_value_usd * exchange_rate
            luxury_rate = config.TAX_RATES["LUXURY_TAX"]["rate"]
            luxury_tax = excess_value_lkr * luxury_rate

            self.results["calculations"].append(
                {
                    "step": "Luxury Tax",
                    "description": f"Luxury Tax at {luxury_rate * 100}% on value above ${luxury_threshold:,.0f}",
                    "value_lkr": luxury_tax,
                    "formula": f"(${cif_usd:,.2f} - ${luxury_threshold:,.0f}) × {exchange_rate:.2f} × {luxury_rate}",
                }
            )

            self.running_total += luxury_tax
            self.declare(Fact(luxury_tax=luxury_tax, step_completed="luxury_tax"))
        else:
            self.results["calculations"].append(
                {
                    "step": "Luxury Tax",
                    "description": f"Not applicable (CIF ≤ ${luxury_threshold:,.0f})",
                    "value_lkr": 0,
                    "formula": "N/A",
                }
            )
            self.declare(Fact(luxury_tax=0, step_completed="luxury_tax"))

    @Rule(Fact(step_completed="luxury_tax"))
    def calculate_vat(self):
        """Rule: Calculate Value Added Tax (VAT)"""
        vat_rate = config.TAX_RATES["VAT"]
        vat_amount = self.running_total * vat_rate

        self.results["calculations"].append(
            {
                "step": "Value Added Tax (VAT)",
                "description": f"VAT at {vat_rate * 100}% on cumulative value",
                "value_lkr": vat_amount,
                "formula": f"{self.running_total:,.2f} × {vat_rate}",
            }
        )

        self.running_total += vat_amount
        self.declare(Fact(vat_amount=vat_amount, step_completed="vat"))

    @Rule(Fact(step_completed="vat"))
    def calculate_sscl(self):
        """Rule: Calculate Social Security Contribution Levy (SSCL)"""
        sscl_rate = config.TAX_RATES["SSCL"]
        sscl_amount = self.running_total * sscl_rate

        self.results["calculations"].append(
            {
                "step": "Social Security Contribution Levy (SSCL)",
                "description": f"SSCL at {sscl_rate * 100}% on cumulative value",
                "value_lkr": sscl_amount,
                "formula": f"{self.running_total:,.2f} × {sscl_rate}",
            }
        )

        final_total = self.running_total + sscl_amount

        self.results["calculations"].append(
            {
                "step": "FINAL LANDED COST",
                "description": "Total cost including all taxes and levies",
                "value_lkr": final_total,
                "formula": "Sum of all components",
            }
        )

        self.results["total_cost_lkr"] = final_total
        self.declare(Fact(sscl_amount=sscl_amount, step_completed="sscl"))
        self.declare(Fact(final_decision="approved"))

    # ============================================================================
    # HELPER METHODS
    # ============================================================================

    def _calculate_vehicle_age(self, manufacture_date: datetime) -> int:
        """Calculate vehicle age in years"""
        current_date = datetime.now()
        age = current_date.year - manufacture_date.year
        if current_date.month < manufacture_date.month:
            age -= 1
        return age

    def _get_excise_rate(self, fuel_type: str, capacity: float) -> float:
        """Get excise duty rate based on fuel type and engine capacity/power"""
        excise_config = config.TAX_RATES["EXCISE"][fuel_type]

        # Determine the key to use (cc or kw)
        key = "max_kw" if fuel_type == "electric" else "max_cc"

        for range_config in excise_config["ranges"]:
            if capacity <= range_config[key]:
                return range_config["rate"]

        return excise_config["ranges"][-1]["rate"]

    def get_results(self) -> Dict[str, Any]:
        """Return the results of the expert system analysis"""
        return self.results
