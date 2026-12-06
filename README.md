# 💊 PharmaPulse-ai
### Offline-First Pharmacy Inventory Intelligence, Stockout Prediction & Reorder Recommendation System

**PharmaPulse-ai** is an intelligent pharmacy inventory management and decision-support application designed to identify potential medicine stockouts, detect partial dispensing scenarios, monitor expiry-related inventory risks, and recommend appropriate medicine reorder quantities.

The project combines **deterministic inventory analytics, historical dispensing data, demand-based stock calculations, and optional Generative AI assistance** to help pharmacies make informed inventory management decisions.

Built using **Python 3.14 and Gradio 6.33.0**, PharmaPulse-ai provides an interactive, high-contrast pastel user interface that supports both manually entered inventory scenarios and historical dispensing dataset inspection.

A key design principle is its **offline-first and quota-conscious architecture**. All essential inventory calculations operate using deterministic mathematical logic without requiring an external AI API. Gemini-powered restock guidance is available as an optional enhancement and remains disabled by default.

🌐 **Live Demo:** https://pharmapulse-ai-l2y9.onrender.com

<sub>Deployed on Render Free Tier. The application may take approximately 30–60 seconds to wake up after a period of inactivity.</sub>

---

## 📸 Application Preview

![PharmaPulse-ai Live UI](assets/demo-ui.png)

*Interactive Gradio interface for pharmacy inventory assessment and dispensing data inspection.*

---

## 📌 Table of Contents

1. [Project Overview](#-project-overview)
2. [Problem Statement](#-problem-statement)
3. [Project Objectives](#-project-objectives)
4. [How PharmaPulse-ai Works](#-how-pharmapulse-ai-works)
5. [Key Features](#-key-features)
6. [Inventory Intelligence and Mathematical Logic](#-inventory-intelligence-and-mathematical-logic)
7. [Dataset Integration](#-dataset-integration)
8. [System Architecture](#-system-architecture)
9. [Technology Stack](#-technology-stack)
10. [Project Structure](#-project-structure)
11. [Installation and Local Execution](#-installation-and-local-execution)
12. [Application API and Programmatic Usage](#-application-api-and-programmatic-usage)
13. [Command-Line Usage](#-command-line-usage)
14. [Optional Gemini AI Integration](#-optional-gemini-ai-integration)
15. [Deployment on Render](#-deployment-on-render)
16. [Expected Outcomes](#-expected-outcomes)
17. [Future Enhancements](#-future-enhancements)
18. [Limitations](#-limitations)
19. [Disclaimer](#-disclaimer)
20. [Author](#-author)

---

## 💡 Project Overview

Pharmacy inventory management requires continuous monitoring of medicine availability, consumption patterns, replenishment schedules, and product expiry dates.

Maintaining appropriate stock levels is important because insufficient inventory can interrupt medicine availability, while excessive inventory can increase storage costs and the possibility of medicines expiring before they are dispensed.

**PharmaPulse-ai addresses these challenges through an inventory intelligence system that evaluates medicine stock levels against estimated daily demand and supplier lead times.**

The application provides two primary assessment workflows:

- **Manual Stock Assessment:** Allows users to enter medicine inventory information and evaluate its stockout risk using configurable demand, lead-time, and safety-buffer parameters.
- **Historical Dataset Inspection:** Allows users to examine cached Kaggle dispensing records and identify relevant inventory alerts, including flagged stockouts, partial dispensing, and expiry risks.

The system calculates inventory indicators, determines the stock health status, estimates the recommended reorder quantity, and highlights potential demand shortfalls.

Additionally, users can optionally enable Gemini-based assistance to obtain a natural-language restocking brief based on the calculated inventory assessment.

Unlike systems that depend entirely on external AI services, PharmaPulse-ai keeps its core decision-making logic independent of LLM availability.

---

## 🚨 Problem Statement

Traditional pharmacy inventory management can involve several challenges:

- **Unexpected Stockouts:** Medicines may become unavailable when consumption exceeds the available inventory before the next replenishment.
- **Inaccurate Reordering:** Ordering decisions made without considering average daily demand and supplier lead time can result in insufficient or excessive stock.
- **Partial Dispensing:** A pharmacy may not have enough stock to fulfil the entire requested quantity of a medicine.
- **Expiry-Related Inventory Risks:** Medicines approaching their expiry dates require attention to avoid unnecessary inventory losses.
- **Limited Inventory Visibility:** Historical dispensing records may contain useful information about consumption patterns and stock-related issues that are difficult to interpret manually.
- **Dependency on External AI Services:** Inventory systems that rely exclusively on external AI APIs may face availability limitations, network dependency, or API usage restrictions.

PharmaPulse-ai aims to address these challenges by combining mathematical inventory assessment with historical dataset inspection and optional AI-assisted recommendations.

---

## 🎯 Project Objectives

The primary objectives of PharmaPulse-ai are:

1. Develop an interactive application for assessing pharmacy inventory health.
2. Estimate medicine reorder points using daily demand and supplier lead time.
3. Identify medicines that are critically low in stock or require replenishment.
4. Calculate the estimated number of days for which current inventory will remain sufficient.
5. Recommend reorder quantities based on target inventory coverage.
6. Detect and highlight stockout, partial-dispensing, and expiry-related dataset alerts.
7. Integrate cached Kaggle dispensing data for historical record inspection.
8. Provide optional Gemini-powered natural-language restocking guidance.
9. Maintain an offline-first architecture that does not require an AI API for essential functionality.
10. Provide programmatic access to inventory assessment and dataset inspection through Gradio API endpoints.

---

## ⚙️ How PharmaPulse-ai Works

The application follows a structured inventory assessment workflow.

### Step 1: Inventory Data Input

The system receives medicine inventory information through either of its assessment workflows.

**Manual assessment inputs:**

- Medicine name or identifier
- Current available stock
- Estimated daily demand
- Supplier lead time in days
- Target inventory coverage in days
- Safety buffer multiplier
- Optional Gemini AI assistance

**Historical dataset inspection:**

- Cached Kaggle dispensing dataset
- Selected dataset row index
- Optional AI-generated restocking guidance

### Step 2: Inventory Calculations

The application evaluates the available stock against estimated consumption and replenishment requirements.

It calculates:

- Reorder point
- Days of inventory coverage
- Recommended order quantity
- Potential demand shortfall

### Step 3: Stock Health Classification

Based on the calculated inventory indicators, the system assigns a stock health category:

| Status | Description |
|---|---|
| CRITICAL | Inventory is insufficient or has reached a critical stock condition. |
| LOW_STOCK | Inventory requires attention and may need replenishment. |
| HEALTHY | Current inventory is sufficient according to the configured assessment criteria. |

### Step 4: Dataset Alert Identification

For historical dispensing records, the application identifies relevant dataset alerts, including:

- `STOCKOUT_FLAGGED`
- `PARTIAL_DISPENSE`
- `EXPIRY_RISK`

These alerts help highlight inventory-related situations that may require further investigation.

### Step 5: Restocking Recommendation

The application calculates a recommended order quantity using the configured demand and inventory coverage parameters.

If Gemini assistance is enabled, the system can additionally prepare a natural-language restocking brief.

### Step 6: Results and Decision Support

The final assessment provides structured inventory information that can support pharmacy stock monitoring and replenishment decisions.

---

## 🚀 Key Features

### 1. ⚡ Offline-First Inventory Intelligence

PharmaPulse-ai performs its essential inventory calculations using deterministic mathematical formulas.

- Does not require Gemini API access for stock assessment.
- Works with locally available inventory information.
- Uses configurable safety-buffer and inventory-coverage parameters.
- Supports cached Kaggle dispensing records.
- Avoids unnecessary external API requests.

**Default configuration:**

| Parameter | Default Value |
|---|---:|
| Safety Buffer | 1.2 |
| Target Inventory Coverage | 14.0 days |
| Gemini Integration | Disabled |
| Default LLM Usage | `False` |

### 2. 📊 Manual Stockout Assessment

The manual assessment functionality evaluates custom medicine inventory scenarios.

Users can provide inventory information and receive:

- Stock health status
- Reorder point
- Days of inventory coverage
- Recommended order quantity
- Dataset-related alerts, where applicable
- Estimated demand shortfall

**API endpoint:** `/assess_stockout`

### 3. 🧪 Historical Kaggle Dataset Inspection

The dataset inspector enables users to examine individual records from the locally cached dispensing dataset.

It supports inspection of selected records from:

` .kaggle_cache/dispensing.csv `

Example row indices:

- `2265`
- `1133`
- `2889`

The inspector surfaces relevant information, including:

- Dispensing-related inventory information
- Potential demand shortfalls
- Stockout flags
- Partial dispensing indicators
- Expiry-related risks

**API endpoint:** `/inspect_cached_row`

### 4. 📦 Intelligent Reorder Recommendations

The system calculates reorder requirements using inventory demand, supplier lead time, and configurable safety parameters.

This helps users understand when additional inventory may be required and how much stock should be ordered to meet the target coverage.

### 5. 🤖 Optional Gemini AI Assistance

Gemini integration provides an additional natural-language layer for interpreting inventory assessments.

It is optional and disabled by default.

This ensures that:

- Core inventory calculations remain independent of Gemini.
- API quota is not consumed unintentionally.
- Users explicitly opt in when AI-generated guidance is required.

### 6. 🎨 Interactive Gradio Interface

The application uses Gradio 6.33.0 to provide an accessible web-based interface.

The interface includes:

- High-contrast pastel visual styling
- Manual inventory assessment
- Historical dataset inspection
- Structured assessment outputs
- Optional AI assistance controls

### 7. 🔌 Programmatic API Access

The application's Gradio endpoints can also be accessed programmatically using the `gradio_client` Python library.

This makes the inventory assessment functionality reusable from other Python applications and development workflows.

---

## 🧮 Inventory Intelligence and Mathematical Logic

PharmaPulse-ai uses deterministic inventory calculations to evaluate stock health and replenishment requirements.

### 1. Reorder Point Calculation

The reorder point represents the estimated inventory level at which replenishment should be considered.

The application uses:

**Formula:**

`Reorder Point = Daily Demand × Lead Time × Safety Buffer`

Where:

- Daily Demand = Estimated medicine consumption per day.
- Lead Time = Number of days required for supplier replenishment.
- Safety Buffer = Additional inventory protection multiplier.

**Example:**

Consider the following inventory scenario:

| Parameter | Value |
|---|---:|
| Daily Demand | 10 units |
| Supplier Lead Time | 4 days |
| Safety Buffer | 1.2 |

Calculation:

`Reorder Point = 10 × 4 × 1.2`

`Reorder Point = 48 units`

Therefore, the reorder point for this scenario is 48 units.

### 2. Days of Inventory Coverage

Days of coverage estimates how long the current stock can satisfy the expected daily demand.

**Formula:**

`Days of Cover = Current Stock / Daily Demand`

Example:

- Current Stock = 100 units
- Daily Demand = 10 units

`Days of Cover = 100 / 10 = 10 days`

The available inventory is estimated to cover approximately 10 days of demand.

### 3. Recommended Reorder Quantity

The application uses the target inventory coverage to estimate the quantity required for replenishment.

**Conceptual calculation:**

`Target Stock = Daily Demand × Target Cover Days`

`Recommended Order = max(0, Target Stock - Current Stock)`

Example:

- Daily Demand = 10 units
- Target Cover = 14 days
- Current Stock = 50 units

`Target Stock = 10 × 14 = 140 units`

`Recommended Order = max(0, 140 - 50)`

`Recommended Order = 90 units`

The exact assessment behavior is governed by the implemented `src/stockout.py` logic.

### 4. Demand Shortfall

Demand shortfall represents the potential difference between the required medicine quantity and the quantity available.

It helps highlight situations where the current inventory may not be sufficient to meet dispensing requirements.

### 5. Stock Health Assessment

The calculated indicators are used to classify the medicine inventory into one of three categories:

- `CRITICAL`
- `LOW_STOCK`
- `HEALTHY`

This classification provides a simplified representation of the current inventory condition.

---

## 📂 Dataset Integration

PharmaPulse-ai supports cached Kaggle dataset integration for examining historical dispensing records.

The local cache is designed to avoid repeated dataset downloads and unnecessary network requests.

**Supported cache location:**

```text
.kaggle_cache/
├── dispensing.csv
└── drugs.csv
```

### Dataset Processing

The dataset integration module handles:

- Loading medicine lookup information.
- Reading cached dispensing records.
- Converting dataset rows into inventory contexts.
- Preparing historical records for stock assessment.
- Identifying relevant dataset alerts.

### Dataset Alerts

| Alert | Meaning |
|---|---|
| `STOCKOUT_FLAGGED` | The dataset record indicates a potential stockout condition. |
| `PARTIAL_DISPENSE` | The dispensing record indicates that the requested quantity may not have been fully dispensed. |
| `EXPIRY_RISK` | The record indicates a potential medicine expiry-related inventory risk. |

**Important:** These alerts are based on the available dataset information and implemented detection logic. They should be interpreted as inventory monitoring indicators rather than independently verified real-world events.

---

## 🏗️ System Architecture

The project follows a modular architecture that separates the user interface, inventory calculations, dataset processing, and optional AI assistance.

```text
                  USER
                   |
                   v
          GRADIO WEB INTERFACE
             gradio_app.py
                   |
          +--------+--------+
          |                 |
          v                 v
   MANUAL ASSESSMENT   DATASET INSPECTOR
          |                 |
          v                 v
      STOCKOUT          DATASET LOADER
      ENGINE                 |
          |                  v
          |             INVENTORY
          |              CONTEXT
          |                  |
          +--------+---------+
                   |
                   v
          INVENTORY ANALYSIS
                   |
          +--------+---------+
          |                  |
          v                  v
    STOCK HEALTH       REORDER AND
    CLASSIFICATION     SHORTFALL
          |                  |
          +--------+---------+
                   |
                   v
           STRUCTURED RESULTS
                   |
                   v
        OPTIONAL GEMINI ASSISTANCE
                   |
                   v
          RESTOCKING BRIEF
```

### Core Modules

**1. `gradio_app.py`**

Provides the interactive web application and exposes the assessment and dataset inspection endpoints.

**2. `context.py`**

Defines the inventory context and fundamental inventory calculations, including reorder point, days of coverage, and dataset alerts.

**3. `dataset_loader.py`**

Handles cached Kaggle CSV loading, medicine lookup, and conversion of dataset rows into inventory contexts.

**4. `stockout.py`**

Implements the stockout assessment logic and generates structured stock assessment results.

**5. `assistant.py`**

Coordinates restocking brief generation, command-line execution, and optional Gemini integration.

**6. `prompts.py`**

Contains the system instructions and prompt-building logic used for optional AI-assisted inventory guidance.

---

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python 3.14 |
| Frontend / UI | Gradio 6.33.0 |
| Inventory Analytics | Python-based deterministic calculations |
| Data Processing | CSV, Pandas (where used by the implementation) |
| Dataset Integration | Kaggle |
| Generative AI | Google Gemini API (Optional) |
| API Interface | Gradio Client |
| Environment Configuration | Environment Variables, `.env` |
| Version Control | Git and GitHub |
| Deployment | Render |
| Application Architecture | Modular Python Application |

---

## 📁 Project Structure

```text
PharmaPulse-ai/
│
├── gradio_app.py
│   └── Main Gradio application, user interface,
│       and API endpoints.
│
├── requirements.txt
│   └── Python dependencies and package versions.
│
├── README.md
│   └── Project documentation.
│
├── render.yaml
│   └── Render deployment configuration.
│
├── .env.example
│   └── Environment variable configuration template.
│
├── assets/
│   └── demo-ui.png
│       └── Application interface screenshot.
│
├── .kaggle_cache/
│   ├── dispensing.csv
│   └── drugs.csv
│       └── Locally cached Kaggle datasets (gitignored).
│
└── src/
    │
    ├── context.py
    │   └── InventoryContext dataclass,
    │       reorder_point, days_of_cover,
    │       and dataset_alerts.
    │
    ├── dataset_loader.py
    │   └── Kaggle CSV loading, medicine lookup,
    │       and dataset row conversion.
    │
    ├── assistant.py
    │   └── Restocking brief generation,
    │       CLI runner, and Gemini integration.
    │
    ├── prompts.py
    │   └── System prompts and stockout
    │       prompt-building logic.
    │
    └── stockout.py
        └── Stockout evaluation and
            StockoutAssessment.
```

---

## 💻 Installation and Local Execution

Follow these steps to run PharmaPulse-ai locally.

### Prerequisites

- Python 3.14
- Git
- pip package manager
- Internet connection for initial dependency installation

### Step 1: Clone the Repository

```bash
git clone https://github.com/VartikaRaj2512/PharmaPulse-ai.git
```

### Step 2: Navigate to the Project Directory

```bash
cd PharmaPulse-ai
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Launch the Application

```bash
python gradio_app.py
```

### Step 5: Open the Application

Navigate to:

```text
http://127.0.0.1:7860
```

The application binds to:

```text
0.0.0.0:${PORT:-7860}
```

This allows it to work both locally and in hosting environments that provide a `PORT` environment variable.

---

## 🔌 Application API and Programmatic Usage

PharmaPulse-ai supports programmatic interaction through Gradio's API interface.

The `gradio_client` library can be used to access the application's endpoints from Python.

### Install Gradio Client

```bash
pip install gradio_client
```

### Example: Access the Application

```python
from gradio_client import Client

client = Client("http://127.0.0.1:7860/")
```

### 1. Manual Stock Assessment

The `/assess_stockout` endpoint accepts custom inventory parameters and returns the stock assessment.

```python
manual = client.predict(
    medicine_name="D08",
    current_stock=2379,
    daily_demand=349.0,
    lead_time_days=4,
    target_cover_days=14.0,
    safety_buffer=1.2,
    use_llm=False,
    api_name="/assess_stockout",
)

print(manual)
```

### 2. Historical Dataset Row Inspection

The `/inspect_cached_row` endpoint allows individual cached Kaggle records to be inspected.

```python
for row_index in (2265, 1133, 2889):

    row = client.predict(
        row_index=row_index,
        use_llm=False,
        api_name="/inspect_cached_row",
    )

    print(row)
```

### Complete API Example

```python
from gradio_client import Client

client = Client("http://127.0.0.1:7860/")

# Manual inventory assessment
manual = client.predict(
    medicine_name="D08",
    current_stock=2379,
    daily_demand=349.0,
    lead_time_days=4,
    target_cover_days=14.0,
    safety_buffer=1.2,
    use_llm=False,
    api_name="/assess_stockout",
)

print("Manual Assessment:")
print(manual)

# Historical dispensing dataset inspection
for index in [2265, 1133, 2889]:

    result = client.predict(
        row_index=index,
        use_llm=False,
        api_name="/inspect_cached_row",
    )

    print(f"Dataset Row: {index}")
    print(result)
```

**Quota protection:** Both examples explicitly use `use_llm=False`, ensuring that these operations do not require Gemini-generated guidance.

---

## 🖥️ Command-Line Usage

The project also supports command-line inventory assessment through the assistant module.

Example:

```bash
python -m src.assistant --medicine "Amoxicillin 500mg" --stock 25 --demand 10 --lead-time 4
```

This allows inventory scenarios to be evaluated without interacting with the Gradio web interface.

---

## 🤖 Optional Gemini AI Integration

PharmaPulse-ai includes optional Google Gemini integration for generating natural-language restocking guidance.

The AI component is designed as an additional interpretation layer rather than a dependency of the core inventory calculation engine.

### Configuration

1. Create a copy of `.env.example`.
2. Rename the copied file to `.env`.
3. Configure your Gemini API key using the variable expected by the application.

Example:

```env
LLM_API_KEY=your_gemini_api_key
DEFAULT_SAFETY_BUFFER=1.2
```

### Enabling AI Assistance

Gemini assistance can be enabled explicitly through the supported application configuration or programmatic interface.

```python
use_llm=True
```

The CLI also supports the optional `--llm` flag.

### Why Is Gemini Disabled by Default?

The project intentionally uses:

```python
use_llm=False
```

This design provides several advantages:

- Prevents unintended Gemini API usage.
- Helps conserve free-tier API quota.
- Keeps essential calculations independent of external AI services.
- Allows users to evaluate inventory without requiring an AI API key.
- Makes the application more suitable for offline-first inventory analysis.

**The mathematical stockout assessment remains the primary source of inventory calculations. Gemini is an optional assistance feature.**

---

## ☁️ Deployment on Render

PharmaPulse-ai is deployed using Render's cloud hosting platform.

🌐 **Live Application:** https://pharmapulse-ai-l2y9.onrender.com

The repository includes a `render.yaml` Blueprint configuration for deployment.

### Deployment Steps

**1. Push the Latest Code to GitHub**

```bash
git add .
git commit -m "Update PharmaPulse-ai"
git push origin main
```

**2. Open Render**

Visit:

https://render.com

Sign in using your GitHub account.

**3. Create a New Blueprint**

- Select **New +**.
- Choose **Blueprint**.
- Connect your GitHub repository.
- Select `VartikaRaj2512/PharmaPulse-ai`.
- Follow the deployment instructions.

**4. Configure Build and Start Commands**

Build Command:

```bash
pip install -r requirements.txt
```

Start Command:

```bash
python gradio_app.py
```

The application automatically uses the hosting environment's assigned port.

**5. Optional Gemini Configuration**

Add `LLM_API_KEY` to the Render environment variables only if Gemini assistance is required.

The application continues to use its default quota-safe configuration when AI assistance is not enabled.

---

## 📈 Expected Outcomes

PharmaPulse-ai provides a structured approach to pharmacy inventory assessment.

The expected outcomes include:

- Improved visibility into current medicine stock conditions.
- Early identification of potential stockout scenarios.
- Demand-based reorder point estimation.
- Calculation of inventory coverage in days.
- Quantitative reorder quantity recommendations.
- Identification of partial dispensing and expiry-related alerts in historical records.
- Easier inspection of cached dispensing information.
- Reduced dependence on external AI services for essential calculations.
- Reusable inventory assessment functionality through programmatic API access.

The application is intended to support inventory monitoring and decision-making rather than replace professional pharmacy inventory procedures.

---

## 🔮 Future Enhancements

The current implementation establishes the foundation for an intelligent pharmacy inventory decision-support system.

Potential future improvements include:

1. **Demand Forecasting:** Introduce machine learning models to predict future medicine consumption using historical dispensing patterns.
2. **Multi-Pharmacy Inventory Management:** Support inventory monitoring across multiple pharmacy branches and storage locations.
3. **Automated Replenishment Alerts:** Introduce configurable notifications when medicine inventory reaches its reorder threshold.
4. **Expiry-Date Forecasting:** Improve expiry-risk analysis using medicine batch numbers, manufacturing dates, and expiry dates.
5. **Inventory Visualization:** Add interactive charts to display demand trends, stock levels, and historical dispensing patterns.
6. **Advanced Stockout Prediction:** Explore time-series forecasting and machine learning techniques for estimating future stockout risk.
7. **Database Integration:** Introduce persistent inventory storage for managing medicine records, transactions, and replenishment history.
8. **Role-Based Access:** Add separate interfaces for pharmacists, inventory managers, and administrators.
9. **Supplier Management:** Include supplier information, lead-time tracking, and replenishment history.
10. **Enhanced Reporting:** Generate downloadable inventory reports and stock monitoring summaries.

---

## ⚠️ Limitations

- Inventory calculations depend on the accuracy of the provided stock and demand information.
- The reorder point is an estimate based on configured demand, lead time, and safety-buffer parameters.
- Historical dataset alerts depend on the fields and detection rules available in the source data.
- Cached dataset inspection requires the relevant CSV files to be available locally.
- Gemini-generated guidance requires an appropriately configured API key and network connectivity.
- The Render Free Tier may introduce application wake-up delays after inactivity.
- The application is currently a decision-support prototype and does not independently validate medicine prescriptions, dispensing decisions, or clinical suitability.

---

## ⚕️ Disclaimer

**PharmaPulse-ai is an educational and technical project focused on pharmacy inventory intelligence and stock management.**

It is designed to assist with inventory monitoring, stockout assessment, and replenishment planning.

The application is not a substitute for professional pharmacists, clinical judgment, validated pharmaceutical supply-chain systems, or regulatory inventory procedures.

All inventory recommendations should be independently reviewed before being used in actual pharmacy operations.

---


Contributions, suggestions, and constructive feedback are welcome!

**PharmaPulse-ai — Making Pharmacy Inventory Management More Intelligent, Predictable, and Accessible.** 💊
