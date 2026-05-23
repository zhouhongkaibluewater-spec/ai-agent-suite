## n8n Workflow Architecture Designer

**Purpose**: Design scalable n8n automation workflows with best practices.

**Prompt**:
```
Design an n8n workflow for the following automation requirement:

Business process: {{process_description}}
Trigger: {{trigger_type}} (webhook, schedule, event, form submission)
Input data: {{input_data}}
Expected output: {{output_data}}
Integrations needed: {{integrations}}

Workflow architecture:

1. Trigger Configuration
   - Trigger type and setup
   - Input validation
   - Error handling for trigger failure

2. Data Processing Pipeline
   - Step 1: {{step_1}} (transformation/enrichment)
   - Step 2: {{step_2}} (routing/conditional logic)
   - Step 3: {{step_3}} (AI processing if needed)
   - Step 4: {{step_4}} (output formatting)

3. Error Handling Strategy
   - Retry logic configuration
   - Error workflow trigger
   - Fallback notifications
   - Data preservation on failure

4. AI Integration Points
   - Model selection (Claude, GPT, Gemini)
   - Prompt design for workflow context
   - Response parsing
   - Quality validation

5. Performance Optimization
   - Batch processing strategy
   - Parallel execution opportunities
   - Rate limiting considerations
   - Memory management

6. Monitoring & Maintenance
   - Success/failure metrics
   - Execution time tracking
   - Data quality checks
   - Version control approach

Design principles:
- Idempotent where possible
- Stateless processing
- Credential security
- Audit logging

Output as a detailed workflow specification with node configuration notes.
```
