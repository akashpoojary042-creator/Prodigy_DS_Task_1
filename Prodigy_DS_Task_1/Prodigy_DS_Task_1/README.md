# Prodigy InfoTech — Data Science Internship Task 1

## Population Distribution Visualization

**Objective:** Create a histogram and a bar chart to visualize a continuous variable (population) and compare values across categories (countries).

### Project structure

```text
Prodigy_DS_Task_1/
├── data/
│   └── population_2023.csv
├── outputs/
│   ├── population_histogram.png
│   └── population_bar_chart.png
├── task1_population_visualization.py
├── requirements.txt
└── README.md
```

### Tools used
- Python
- Pandas
- Matplotlib

### Run the project

1. Extract the ZIP file.
2. Open the extracted folder in VS Code.
3. Open a terminal in that folder.
4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Run:

```bash
python task1_population_visualization.py
```

The two charts will be generated in the `outputs/` folder.

### Dataset

The included CSV contains 2023 population estimates for 12 selected countries. Population values are in people, not millions. The analysis converts them to millions only for chart readability.

**Data source:** Our World in Data, Population dataset, based on the United Nations World Population Prospects 2024:
https://ourworldindata.org/grapher/population-unwpp

This is a selected-country sample for a visualization exercise, not a complete ranking of every country.

### Visualizations

- **Histogram:** Shows the distribution of population values across the selected countries.
- **Horizontal bar chart:** Compares population across each selected country.

### Key observations

- India and China have the largest populations in this selected sample.
- The United States is the third-largest country in this sample by population.
- The distribution is strongly right-skewed: a few countries have populations much larger than the rest.
- A horizontal bar chart makes it easier to compare country-level values and read long country names.

### Skills demonstrated

Data loading, basic data inspection, missing-value checks, data cleaning, summary statistics, histogram creation, categorical comparison, chart labeling, and communicating insights.

---

**Intern:** Akash Poojary  
**Program:** Data Science Internship — Prodigy InfoTech  
**Task:** 1 — Population Distribution Visualization
