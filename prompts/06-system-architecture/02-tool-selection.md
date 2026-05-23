## AI Tool & Framework Selection Guide

**Purpose**: Evaluate and select AI tools based on project requirements.

**Prompt**:
```
Evaluate and recommend AI tools/frameworks for the following project:

Project type: {{project_type}}
Budget: {{budget}}
Team skill level: {{team_skill_level}}
Scale requirements: {{scale_requirements}}
Deployment environment: {{deployment_env}}

Evaluation criteria:

1. LLM Provider Selection
   Candidates: Claude, GPT-4, Gemini, Llama (self-hosted), Mistral
   Compare on:
   - Performance on {{task_type}}
   - Cost per token (input/output)
   - Latency (P50, P95)
   - Context window
   - Rate limits
   - Data privacy/training policy

2. Agent Framework
   Candidates: LangChain, LangGraph, AutoGen, CrewAI, n8n AI
   Compare on:
   - Orchestration capabilities
   - Tool/function calling
   - Memory management
   - Multi-agent support
   - Production readiness
   - Community and support

3. Vector Database
   Candidates: Pinecone, Weaviate, Qdrant, Supabase, PGVector
   Compare on:
   - Performance at scale
   - Hybrid search
   - Filtering capabilities
   - Hosting options
   - Cost structure

4. Deployment Infrastructure
   Options: AWS, GCP, Azure, Vercel, Railway, self-hosted
   Compare on:
   - GPU availability
   - Serverless options
   - Cost at projected scale
   - Region availability

For each category, provide:
- Decision matrix with weighted scores
- Winner recommendation
- Implementation considerations
- Migration path if scaling

Output as structured comparison with final recommendation.
```
