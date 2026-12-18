# Retail Sales Data Pipeline using Snowflake

## Project Overview

An end-to-end retail sales data engineering project developed using Snowflake and Python.

The project processes synthetic retail transaction data and demonstrates data ingestion, SQL transformations, data quality validation, incremental processing, automation and performance optimization.

## Technology Stack

- Snowflake
- Snowflake SQL
- Python
- CSV
- Snowflake Internal Stage
- COPY INTO
- Streams
- Tasks
- MERGE
- Git and GitHub

## Architecture

Python Data Generator → CSV → Snowflake Internal Stage → RAW → STAGING → CURATED → Analytical Summary Tables.

Incremental processing is implemented using Snowflake Streams, Tasks and MERGE.

## Project Implementation

### Day 1 – Data Ingestion
- Created database and RAW, STAGING and CURATED schemas.
- Generated synthetic retail transactions.
- Created an internal stage and CSV file format.
- Loaded data using COPY INTO.
- Reconciled source and loaded record counts.

### Day 2 – Transformations and Data Quality
- Implemented SQL transformations.
- Standardized data and handled invalid records.
- Removed duplicate Order IDs.
- Created the curated sales fact table.
- Implemented automated data quality checks.
- Validated revenue calculations.

### Day 3 – Incremental Processing
- Created a Snowflake Stream.
- Configured scheduled Task-based processing.
- Implemented MERGE-based inserts and updates.
- Tested multiple incremental batches.
- Validated duplicate prevention and execution history.

### Day 4 – Performance Optimization
- Benchmarked five analytical queries.
- Reviewed Query Profiles.
- Created monthly and product-level summary tables.
- Compared baseline and optimized performance.
- Evaluated warehouse usage and optimization opportunities.

### Day 5 – Final Validation
- Performed end-to-end data validation.
- Verified data quality and revenue calculations.
- Reviewed incremental processing.
- Finalized project documentation and test evidence.

## Key Business Queries

- Monthly revenue analysis.
- Top-performing products.
- Regional sales performance.
- Customer purchase analysis.
- Overall sales KPIs.

## Repository Structure

- scripts/: Python data generation.
- sql/: Snowflake SQL implementation.
- docs/: Architecture and performance findings.
- screenshots/: Execution and validation evidence.
- data/: Sample retail transactions.

## Execution

1. Configure the Snowflake database and schemas.
2. Create the CSV file format and internal stage.
3. Generate synthetic retail transactions.
4. Upload files and execute COPY INTO.
5. Execute transformations and data quality scripts.
6. Configure Streams and Tasks.
7. Execute analytical and performance queries.
8. Run final validation scripts.

## Project Outcome

The project demonstrates practical implementation of an end-to-end Snowflake data pipeline, including batch ingestion, transformations, data quality, CDC-based incremental processing and analytical query optimization.

## Limitations

Performance improvements depend on data volume, warehouse configuration and query execution plans.

Summary tables require refresh mechanisms to remain synchronized with incremental changes.
