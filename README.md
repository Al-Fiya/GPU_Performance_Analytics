# GPU Performance Analytics

A research-oriented project exploring GPU performance, workload behaviour, memory usage, and computational efficiency across different NVIDIA GPU models.

The project combines Python-based exploratory data analysis, statistical comparisons, and an interactive Streamlit dashboard to investigate GPU performance patterns and derive analytical insights.

## Project Overview

GPU performance is an important consideration when evaluating hardware for computationally intensive workloads. This project investigates GPU benchmark and performance records to understand differences across GPU models and workload conditions.

The analysis focuses on:

- Comparing performance across GPU models.
- Evaluating GPU generation-level performance differences.
- Investigating workload-specific performance behaviour.
- Examining reported device memory usage.
- Identifying and analysing timing anomalies.
- Presenting findings through statistical analysis and interactive visualisation.

## Methodology

The project follows a structured analytical workflow:

1. **Data Acquisition:** Preparing benchmark and performance records for analysis.
2. **Data Preparation:** Cleaning, transforming, and standardising GPU information.
3. **Exploratory Data Analysis:** Examining dataset distributions and performance characteristics.
4. **Performance Analysis:** Comparing throughput and memory usage across GPU models.
5. **Statistical Analysis:** Investigating performance differences across workloads and configurations.
6. **Anomaly Analysis:** Identifying unusual timing patterns and examining their distribution.
7. **Dashboard Development:** Building an interactive Streamlit application to explore analytical findings.

## Key Research Areas

- GPU model-level performance comparisons.
- GPU generation-level comparisons.
- Workload-specific performance behaviour.
- Throughput and memory relationships.
- Timing overhead and anomaly patterns.

## Technology Stack

- **Programming:** Python
- **Data Analysis:** Pandas, NumPy
- **Visualisation:** Matplotlib, Seaborn, Plotly
- **Statistical Analysis:** SciPy
- **Dashboard:** Streamlit
- **Environment:** Google Colab, Jupyter Notebook
- **Version Control:** Git and GitHub

## Running the Dashboard

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Launch the Streamlit application:

```bash
streamlit run dashboard/app.py
```

The dashboard requires the processed dataset at the configured project data path. Refer to the project setup instructions before launching the application.

## Important Research Note

The findings represent patterns observed within the dataset and experimental conditions used in the analysis. They should not automatically be generalised to every GPU configuration or computational workload.

Performance can vary depending on hardware configuration, software versions, workload characteristics, and testing conditions.

## Future Scope

Potential extensions include:

- Incorporating additional GPU performance datasets.
- Evaluating performance across different computational workloads.
- Integrating authorised enterprise GPU telemetry.
- Extending comparative analysis to workload-specific performance indicators.
- Developing additional analytical and predictive capabilities.

## Project Focus

GPU Performance Analysis | Exploratory Data Analysis | Statistical Research | Performance Benchmarking | Interactive Visualisation
