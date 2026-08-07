# Marvel Rivals Analytics Project

A modular analytics application that analyzes personal Marvel Rivals hero performance across Vanguards, Strategists, and Duelists.

The project calculates performance metrics, creates role-specific rankings, displays summary tables, and generates charts showing the strongest heroes based on relevant statistics.

## Project Overview

This project is designed to be more than a basic Python script that reads a CSV file.

The goal is to build a professional analytics application that demonstrates:

* Data analytics
* Data engineering
* Python programming
* Modular software design
* Data visualization
* SQL transformation concepts
* Databricks and Delta Lake architecture

The current version uses Python, pandas, and Matplotlib. Future versions will migrate the pipeline to PySpark, Delta Lake, Databricks SQL, scheduled jobs, and an interactive dashboard.

## Current Features

* Loads Marvel Rivals player statistics from a CSV file
* Cleans numeric columns and removes formatting characters
* Separates heroes into Vanguard, Strategist, and Duelist classes
* Calculates reusable performance metrics
* Applies a minimum playtime requirement of 3 hours
* Creates role-specific hero rankings
* Displays rankings as terminal tables
* Generates bar charts for top-performing heroes
* Saves generated charts as PNG files

## Analytics Metrics

### General Metrics

* Win percentage
* Damage per 10 minutes
* KOs per 10 minutes
* Assists per 10 minutes

### Vanguard Metrics

* Damage blocked per 10 minutes
* Damage per 10 minutes
* KOs per 10 minutes
* Assists per 10 minutes
* Win percentage

### Strategist Metrics

* Healing per 10 minutes
* Assists per 10 minutes
* Damage per 10 minutes
* KOs per 10 minutes
* Win percentage

### Duelist Metrics

* Damage per 10 minutes
* KOs per 10 minutes
* Assists per 10 minutes
* Final hits
* Accuracy
* Win percentage

## Minimum Playtime Requirement

Heroes must have at least 3 hours of playtime to qualify for the main rankings.

This requirement helps prevent heroes with very small sample sizes from appearing at the top of a leaderboard because of only a few strong matches.



The CSV-based Python application represents the current local version of the project. The Bronze, Silver, Gold, and Databricks layers represent the planned data engineering architecture.

## Project Structure

```text
Marvel-Rivals-Stats/
│
├── main.py
├── data.py
├── calculations.py
├── vanguard.py
├── strategists.py
├── duelists.py
├── tables.py
├── charts.py
├── requirements.txt
├── Marvel Rivals Stats.csv
│
└── charts_output/
    ├── top_vanguards.png
    ├── top_strategists.png
    └── top_duelists.png
```

### File Responsibilities

#### `main.py`

Runs the complete application by connecting the role analysis, tables, and charts.

#### `data.py`

Loads the CSV file and cleans the dataset so numeric statistics can be used in calculations.

#### `calculations.py`

Contains reusable calculations such as:

* Damage per 10 minutes
* Damage blocked per 10 minutes
* KOs per 10 minutes
* Healing per 10 minutes
* Assists per 10 minutes
* Win percentage

#### `vanguard.py`

Filters Vanguard heroes and creates Vanguard-specific performance statistics.

#### `strategists.py`

Filters Strategist heroes and creates Strategist-specific performance statistics.

#### `duelists.py`

Filters Duelist heroes and creates Duelist-specific performance statistics.

#### `tables.py`

Creates sorted leaderboard tables and applies the minimum-hours filter.

#### `charts.py`

Creates Matplotlib charts and saves them in the `charts_output` folder.

## Technologies Used

* Python
* pandas
* Matplotlib
* Git
* GitHub
* GitHub Codespaces

## Planned Technologies

* PySpark
* Apache Spark
* Delta Lake
* Databricks
* Databricks SQL
* Databricks Dashboards
* Databricks Workflows
* GitHub deployment

## Installation

Clone the repository:

```bash
git clone https://github.com/afolamie/Marvel-Rivals-Stats.git
```

Move into the project directory:

```bash
cd Marvel-Rivals-Stats
```

Install the required Python packages:

```bash
python -m pip install -r requirements.txt
```

The `requirements.txt` file currently includes:

```text
pandas
matplotlib
```

## Running the Project

Run the application from the main project folder:

```bash
python main.py
```

The application will:

1. Load and clean the CSV data
2. Calculate hero performance metrics
3. Filter out heroes with fewer than 3 hours played
4. Display role-specific leaderboard tables
5. Generate role-specific charts
6. Save the charts in the `charts_output` folder

## Chart Output

Generated charts are saved as:

```text
charts_output/top_vanguards.png
charts_output/top_strategists.png
charts_output/top_duelists.png
```

The charts can be opened directly in GitHub Codespaces or viewed through the GitHub repository after they are committed and pushed.

## Current Analysis Approach

Heroes are ranked within their own roles instead of being compared using one universal statistic.

This is important because each Marvel Rivals class has a different responsibility:

* Vanguards create space and absorb damage
* Strategists provide healing and team support
* Duelists focus primarily on damage and eliminations

The current rankings use individual role-specific metrics. A future version will create normalized composite performance scores for each role.

## Data Pipeline Roadmap

### Phase 1: Local Python Analytics

* CSV ingestion
* pandas data cleaning
* Reusable calculation functions
* Role-specific analysis
* Tables and Matplotlib charts

### Phase 2: PySpark Migration

* Replace pandas transformations with PySpark
* Add schema validation
* Create reusable Spark transformation functions
* Add data-quality checks

### Phase 3: Delta Lake Architecture

* Bronze Delta tables for raw data
* Silver Delta tables for cleaned data
* Gold Delta tables for analytics-ready results
* Incremental data processing

### Phase 4: Databricks Analytics

* Databricks SQL queries
* Role and hero leaderboards
* Interactive filters
* Databricks dashboards

### Phase 5: Automation

* Scheduled ingestion jobs
* Automated Bronze, Silver, and Gold refreshes
* Data-quality monitoring
* Dashboard refresh workflows

### Phase 6: API Integration

* Replace or supplement manual CSV input
* Ingest updated Marvel Rivals statistics through an API
* Track changes in performance over time

## Future Improvements

* Add final hits per 10 minutes
* Add matches won and matches played visualizations
* Create normalized role-specific performance scores
* Compare performance across multiple minimum-hour thresholds
* Add scatter plots for accuracy and damage relationships
* Add automated data validation
* Add unit tests for calculation functions
* Add historical performance tracking
* Add a Databricks dashboard
* Add scheduled pipeline jobs
* Add API ingestion when a reliable source is available

## Project Philosophy

This is not just a script that reads a CSV.

The goal is to build a professional analytics application that demonstrates software engineering, data analytics, and data engineering skills. Every new feature should fit into the modular architecture, be reusable where appropriate, and support the eventual migration to Databricks.

## Author

**Afolami Elabanjo**

Data Science student interested in data analytics, data engineering, business intelligence, and building analytics applications.
