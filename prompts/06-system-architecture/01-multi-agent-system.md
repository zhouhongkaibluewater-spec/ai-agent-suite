## Multi-Agent System Architect

**Purpose**: Design multi-agent AI systems with specialized agent roles and orchestration.

**Prompt**:
```
Design a multi-agent AI system for {{use_case}}.

Business requirements:
- Primary goal: {{goal}}
- Users: {{user_count}} concurrent users
- Latency requirement: {{latency}} ms
- Data sources: {{data_sources}}
- Accuracy requirement: {{accuracy}}

Agent architecture:

1. Agent Roles
   - {{agent_1}}: {{role_description_1}}
   - {{agent_2}}: {{role_description_2}}
   - {{agent_3}}: {{role_description_3}}
   - {{agent_4}}: {{role_description_4}}

2. Orchestration Pattern
   - Supervisor/worker vs peer-to-peer vs pipeline
   - Communication protocol between agents
   - State management approach
   - Task decomposition strategy

3. Tool Assignment
   - Tools available to each agent
   - Permission boundaries
   - Tool execution safety
   - Result validation

4. Memory & Context
   - Shared vs isolated memory
   - Context window management
   - Long-term storage strategy
   - Conversation history handling

5. Quality Control
   - Output validation per agent
   - Cross-agent verification
   - Confidence thresholds
   - Human-in-the-loop triggers

6. Error Handling
   - Agent failure recovery
   - Degraded mode operations
   - Timeout handling
   - Escalation paths

Output as a complete architecture specification with agent interaction diagrams.
```
