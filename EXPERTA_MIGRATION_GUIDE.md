# Experta Migration Guide

## Overview
The Vehicle Import Expert System has been refactored to use the **Experta** library for rule-based reasoning with forward-chaining inference.

## Changes Made

### 1. New File: `Inference_engine.py`
- Contains the `VehicleImportInferenceEngine` class that extends `experta.KnowledgeEngine`
- Implements all business rules as declarative rules using `@Rule` decorators
- Uses `VehicleImportFact` class to represent vehicle import data
- Implements forward-chaining inference for:
  - Vehicle age eligibility checks
  - Importer type validation
  - Expat concession eligibility
  - Sequential tax calculations (CID, Surcharge, PAL, Excise, Luxury Tax, VAT, SSCL)

### 2. Updated File: `rules_engine.py`
- Simplified to act as a facade/wrapper around the Experta inference engine
- `VehicleImportAdvisor` class now uses `VehicleImportInferenceEngine` internally
- Maintains backward compatibility with existing code
- Main method `analyze_import()` now:
  1. Creates an inference engine instance
  2. Declares facts with vehicle data
  3. Runs the inference engine
  4. Returns results

## Key Features of Experta Implementation

### Rule-Based Architecture
- **Declarative Rules**: Each business rule is defined separately with `@Rule` decorator
- **Forward-Chaining**: Rules fire automatically when their conditions are met
- **Fact-Based**: System operates on facts declared in the working memory
- **Automatic Inference**: The engine determines the order of rule execution

### Rules Implemented

#### Eligibility Rules
1. `check_vehicle_age` - Validates vehicle age against limits
2. `reject_due_to_age` - Rejects if age exceeds limit
3. `check_private_individual` - Blocks private individual imports (post-2025 ban)
4. `check_registered_importer` - Allows registered importers
5. `check_returning_expat` - Validates expat eligibility and concessions

#### Tax Calculation Rules (Sequential)
1. `calculate_base_value` - Converts CIF to LKR
2. `calculate_cid` - Customs Import Duty (with expat discount if applicable)
3. `calculate_surcharge` - Surcharge on CID
4. `calculate_pal` - Ports and Airport Levy
5. `calculate_excise` - Excise Duty based on fuel type and capacity
6. `calculate_luxury_tax` - Luxury Tax for vehicles above threshold
7. `calculate_vat` - Value Added Tax on cumulative value
8. `calculate_sscl` - Social Security Contribution Levy

### Benefits of Experta

1. **Separation of Concerns**: Rules are separated from control flow
2. **Maintainability**: Easy to add, modify, or remove rules
3. **Transparency**: Each rule is clearly defined and easy to understand
4. **Extensibility**: New rules can be added without modifying existing code
5. **Debugging**: Can trace which rules fired and in what order
6. **Pattern Matching**: Advanced pattern matching for complex conditions

## Usage

The API remains the same. No changes needed in existing code:

```python
from rules_engine import VehicleImportAdvisor

advisor = VehicleImportAdvisor()

results = advisor.analyze_import(
    vehicle_type="motor_cars",
    fuel_type="petrol",
    engine_capacity=1500,
    cif_value_usd=15000,
    manufacture_date=datetime(2023, 1, 1),
    importer_type="registered_importer",
    exchange_rate_lkr=303.95
)

print(results["eligible"])
print(results["total_cost_lkr"])
```

## Dependencies

Make sure `experta` is installed:
```bash
pip install experta
```

Or install all dependencies:
```bash
pip install -r requirements.txt
```

## Architecture Diagram

```
┌─────────────────┐
│   app.py        │
│ (Streamlit UI)  │
└────────┬────────┘
         │
         ▼
┌─────────────────────┐
│ rules_engine.py     │
│ VehicleImportAdvisor│ (Facade)
└────────┬────────────┘
         │
         ▼
┌─────────────────────────────┐
│ Inference_engine.py         │
│ VehicleImportInferenceEngine│
│ (Experta KnowledgeEngine)   │
│                             │
│  ┌──────────────────────┐  │
│  │  Eligibility Rules   │  │
│  │  ├─ Age Check        │  │
│  │  ├─ Importer Type    │  │
│  │  └─ Expat Validation │  │
│  └──────────────────────┘  │
│                             │
│  ┌──────────────────────┐  │
│  │  Tax Calculation     │  │
│  │  ├─ CID              │  │
│  │  ├─ Surcharge        │  │
│  │  ├─ PAL              │  │
│  │  ├─ Excise           │  │
│  │  ├─ Luxury Tax       │  │
│  │  ├─ VAT              │  │
│  │  └─ SSCL             │  │
│  └──────────────────────┘  │
└─────────────────────────────┘
         │
         ▼
┌─────────────────┐
│   config.py     │
│ (Tax Rates &    │
│  Regulations)   │
└─────────────────┘
```

## Testing

Test the system with different scenarios:

1. **Eligible Import**:
   - Registered importer
   - Vehicle within age limit
   - Should calculate all taxes

2. **Age Rejection**:
   - Vehicle exceeds age limit
   - Should reject with age reason

3. **Private Individual Ban**:
   - Importer type: private_individual
   - Should reject with ban message

4. **Expat Concession**:
   - Returning expat with valid criteria
   - Should apply duty discount

## Notes

- The inference engine uses forward-chaining, so rules fire automatically based on facts
- Rules are executed in the order determined by the inference engine's conflict resolution
- The `step_completed` facts ensure sequential execution of tax calculations
- All previous functionality is preserved - this is a refactoring, not a feature change
