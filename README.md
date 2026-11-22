# GPU Performance Analytics

## Research-Oriented Analysis of GPU Performance Across AI Workloads

### Project Overview

This project investigates GPU performance characteristics across two major AI workload categories: Text Generation Large Language Models (LLMs) and Image Generation Diffusion Models.

The research examines GPU utilization, memory consumption, power consumption, and temperature across various GPU configurations.

The objective is to identify performance patterns, compare workload characteristics, evaluate resource utilization, and derive evidence-based insights from high-resolution GPU telemetry data.

### Research Objectives

- Analyze GPU utilization and memory consumption patterns.
- Compare B200 and H100 GPU performance characteristics.
- Investigate differences between LLM and diffusion workloads.
- Examine power consumption and thermal behavior.
- Perform statistical comparisons across workload categories.
- Identify unusual or noteworthy resource utilization patterns.

### Dataset Overview

The project uses high-resolution GPU telemetry data collected across multiple AI workload configurations.

| Characteristic | Description |
|---|---|
| GPU models | NVIDIA B200 and H100 |
| Workload categories | LLM and Diffusion |
| Original CSV recordings | 42 |
| Unique recordings | 32 |
| B200 recordings | 16 |
| H100 recordings | 16 |
| LLM recordings | 18 |
| Diffusion recordings | 14 |
| Rows per recording | 45,000 |
| Columns per recording | 61 |
| GPUs monitored | 8 |
| Recording duration | Approximately 15 minutes |

Duplicate recordings were identified through SHA-256 checksums and excluded from the unique analytical session inventory.

### Dataset Considerations

The analytical workflow is designed to accommodate GPU telemetry data from different sources and experimental environments. Dataset-specific details can be updated as the project evolves.

### Project Workflow

The project follows a structured analytical workflow:

1. Research Problem Definition
2. Dataset Discovery and Acquisition
3. Dataset Inventory and Quality Assessment
4. Data Cleaning and Preparation
5. Exploratory Data Analysis (EDA)
6. GPU Performance Analysis
7. Statistical Comparison of Workloads
8. Performance Pattern Identification
9. Findings and Research Documentation

### Technical Approach

The analysis includes:

- Dataset profiling and schema validation.
- Missing-value and duplicate analysis.
- GPU utilization and memory analysis.
- Resource consumption comparisons.
- Descriptive statistical analysis.
- Workload-level statistical comparisons.
- Identification of notable performance patterns.

### Tools and Technologies

- Python
- Google Colab
- Pandas
- NumPy
- Matplotlib
- Seaborn
- SciPy
- Statistical Analysis
- Data Visualization

### Dataset Limitations

The source telemetry contains missing CPU power and CPU temperature measurements. These variables are therefore not suitable for direct quantitative analysis in the current dataset.

The analysis is also limited to the available GPU configurations, workloads, and recording conditions.

### Project Status

The research and analytical workflow has been completed, including dataset acquisition, quality assessment, exploratory data analysis, GPU performance analysis, statistical comparisons, and identification of notable performance patterns.
The project demonstrates an end-to-end analytical approach to evaluating GPU resource utilization across AI workloads.
This repository contains a curated selection of project documentation, analytical code, and key results.

## Technical Methodology

The project followed a structured analytical workflow:

1. **Data Profiling:** Examined dataset structure, variables, distributions, and data quality.
2. **Data Quality Assessment:** Identified missing values, duplicate records, and potential inconsistencies.
3. **Exploratory Data Analysis:** Investigated GPU utilization, memory consumption, power usage, and temperature patterns.
4. **Performance Comparison:** Compared various GPU behaviour across LLM and diffusion workloads.
5. **Statistical Analysis:** Applied statistical methods to evaluate performance differences and workload patterns.
6. **Performance Pattern Identification:** Examined resource utilization patterns, potential bottlenecks, and anomalies.

