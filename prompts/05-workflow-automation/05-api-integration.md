## API Integration Pattern Designer

**Purpose**: Design robust API integrations following enterprise patterns.

**Prompt**:
```
Design an API integration between our system and {{target_api}}.

API details:
- Base URL: {{base_url}}
- Auth method: {{auth_method}} (API key, OAuth2, JWT, Basic)
- Rate limits: {{rate_limits}} requests per {{time_period}}
- Documentation: {{api_docs_url}}
- Webhook support: {{webhook_support}} (yes/no)

Integration requirements:
- Endpoints to integrate: {{endpoints}}
- Data volume: {{data_volume}}
- Latency requirements: {{latency_requirements}}
- Error tolerance: {{error_tolerance}}

Design:

1. Authentication Flow
   - Credential storage
   - Token refresh mechanism
   - Session management
   - Key rotation strategy

2. Request/Response Handling
   - Request construction patterns
   - Response parsing and validation
   - Pagination handling (cursor, offset, page)
   - Idempotency keys for mutating operations

3. Rate Limiting Strategy
   - Limit detection and tracking
   - Queue management
   - Backoff algorithm
   - Burst handling

4. Error Handling
   - HTTP error mapping (4xx, 5xx)
   - Retry logic per error type
   - Graceful degradation
   - Circuit breaker implementation

5. Webhook/Event Handling (if applicable)
   - Webhook subscription management
   - Payload verification (signatures)
   - Event deduplication
   - Processing idempotency

6. Testing Strategy
   - Mock server requirements
   - Integration test scenarios
   - Sandbox environment usage
   - Load testing approach

Output as a complete integration specification.
```
