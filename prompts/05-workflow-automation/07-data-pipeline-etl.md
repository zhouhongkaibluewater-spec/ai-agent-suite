## ETL/ELT Pipeline Architect

**Purpose**: Design data pipeline architecture for extraction, transformation, and loading.

**Prompt**:
```
Design a data pipeline for:

Source: {{source_type}} (database, API, file, stream)
Target: {{target_type}} (warehouse, data lake, application)
Data type: {{data_type}} (structured, semi-structured, unstructured)
Volume: {{data_volume}} GB/period
Freshness requirement: {{freshness_requirement}}

Pipeline design:

1. Data Extraction
   - Extraction method (full, incremental, CDC)
   - Source connector configuration
   - Schema detection and evolution
   - Extraction scheduling

2. Data Transformation
   - Transformation stages
   - Business logic implementation
   - Data quality rules
   - Enrichment sources
   - Transformation testing

3. Data Loading
   - Loading strategy (append, merge, overwrite)
   - Target schema management
   - Partitioning strategy
   - Load performance optimization

4. Pipeline Orchestration
   - Task dependencies and ordering
   - Parallel execution design
   - Checkpoint and resume
   - Backfill capability

5. Data Quality
   - Validation rules per stage
   - Data profiling automation
   - Quality dashboards
   - Error record handling

6. Operations
   - Monitoring and alerting
   - Cost tracking (compute, storage, API)
   - Pipeline versioning
   - Disaster recovery

Output as complete pipeline specification with architecture diagram.
```
