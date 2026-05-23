## Data Warehouse Schema Designer

**Purpose**: Design scalable data warehouse schemas for analytics and reporting.

**Prompt**:
```
Design a data warehouse schema for {{business_type}} analytics.

Data sources: {{data_sources}}
Volume estimate: {{data_volume}} records/month
Query patterns: {{query_patterns}} (real-time dashboards, ad-hoc analysis, batch reporting)
Warehouse: {{warehouse_platform}} (Snowflake, BigQuery, Redshift, Postgres)

Schema requirements:

1. Fact Tables
   - {{fact_table_1}}: grain, measures, dimensions
   - {{fact_table_2}}: grain, measures, dimensions
   - Additive, semi-additive, non-additive measures

2. Dimension Tables
   - {{dimension_1}}: attributes, hierarchy, SCD type
   - {{dimension_2}}: attributes, hierarchy, SCD type
   - Conformed dimensions (shareable across facts)

3. Staging Layer
   - Raw data ingestion structure
   - Data quality checks
   - Deduplication strategy
   - Schema-on-read vs schema-on-write

4. Mart Layer
   - {{mart_1}}: specific to {{department_1}}
   - {{mart_2}}: specific to {{department_2}}
   - Pre-aggregated tables for performance

5. Data Modeling Approach
   - Star schema vs snowflake vs vault
   - Slowly changing dimensions strategy
   - Partitioning and clustering design
   - Materialized view recommendations

Include:
- Entity-relationship diagram description
- DDL examples for key tables
- Naming conventions
- Data lineage documentation approach
- ELT/ETL pipeline architecture recommendations
- Cost optimization strategies (partition pruning, clustering, compression)
```
