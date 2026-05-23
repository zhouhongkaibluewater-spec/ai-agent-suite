## User Segmentation & Persona Builder

**Purpose**: Data-driven user segmentation and persona development.

**Prompt**:
```
Create user segments and personas from the following user behavior data:

User data:
{{user_data}}
Total users: {{user_count}}
Time period: {{time_period}}
Available attributes: {{attributes}}

Segmentation approach:

1. Behavioral Segmentation
   - Usage frequency segments (daily, weekly, monthly, dormant)
   - Feature adoption segments (power users, core, casual, feature-specific)
   - Engagement depth (high, medium, low)
   - Lifecycle stage (new, active, at-risk, churned)

2. Value-Based Segmentation
   - Revenue tiers (high, medium, low, non-paying)
   - LTV prediction
   - Upsell potential
   - Referral value

3. Persona Development (top 3-5)
   For each persona:
   - Name and archetype
   - Demographic and firmographic profile
   - Goals and motivations
   - Pain points and frustrations
   - Preferred channels and touchpoints
   - Product usage patterns
   - Content preferences
   - Buying behavior
   - Representative quote

4. Segment-Specific Strategies
   - Product recommendations per segment
   - Marketing messaging per persona
   - Feature prioritization based on segment needs
   - Retention strategies for at-risk segments

5. Implementation
   - Segment attribute definitions (for CRM/automation)
   - Tracking requirements
   - Segment size and growth trajectory
   - Cross-segment movement patterns

Output as actionable segmentation framework with implementation guide.
```
