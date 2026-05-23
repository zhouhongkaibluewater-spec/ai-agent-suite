## AI System Security Architecture

**Purpose**: Design security architecture for AI systems handling sensitive data.

**Prompt**:
```
Design a security architecture for an AI system with the following context:

System: {{system_name}}
Data types: {{data_types}} (PII, financial, health, proprietary)
Compliance requirements: {{compliance}} (SOC2, HIPAA, GDPR, PCI-DSS)
Deployment: {{deployment}} (cloud, on-prem, hybrid)
User types: {{user_types}} (internal, external, admin, API)

Security architecture components:

1. Authentication & Authorization
   - Identity provider
   - Authentication methods (SSO, MFA, API keys)
   - Authorization model (RBAC, ABAC)
   - Token management

2. Data Protection
   - Encryption at rest (algorithm, key management)
   - Encryption in transit (TLS configuration)
   - PII detection and masking
   - Data retention and deletion policies

3. LLM-Specific Security
   - Prompt injection prevention
   - Output sanitization
   - Content filtering
   - Training data leakage prevention
   - Rate limiting per user/API key

4. Network Security
   - VPC design and segmentation
   - API gateway configuration
   - WAF rules
   - DDoS protection

5. Audit & Compliance
   - Audit logging structure
   - Log retention and immutability
   - Access reviews
   - Compliance reporting

6. Incident Response
   - Security incident classification
   - Response procedures
   - Forensics capabilities
   - Communication plan

Output as a comprehensive security architecture document.
```
