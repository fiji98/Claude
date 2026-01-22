# Classify Role Directive

## Purpose
Define classification rules for categorizing job opportunities to enable efficient filtering, organization, and prioritization.

## Primary Classification Dimensions

### 1. Role Type

**Backend Engineer**
- Keywords: backend, API, server-side, microservices, database
- Tech: Python, Java, Go, Node.js, SQL, NoSQL
- Focus: Server logic, data processing, system design

**Frontend Engineer**
- Keywords: frontend, UI, user interface, web development
- Tech: React, Vue, Angular, TypeScript, CSS, HTML
- Focus: User experience, client-side logic, responsive design

**Full Stack Engineer**
- Keywords: full stack, full-stack, end-to-end
- Tech: Both frontend and backend technologies
- Focus: Entire application stack

**DevOps/SRE**
- Keywords: DevOps, SRE, infrastructure, platform, reliability
- Tech: Kubernetes, Docker, Terraform, CI/CD, monitoring
- Focus: Infrastructure, deployment, reliability, automation

**Data Engineer**
- Keywords: data engineering, ETL, data pipeline, data warehouse
- Tech: Spark, Airflow, Kafka, SQL, data modeling
- Focus: Data infrastructure, pipelines, warehousing

**Machine Learning Engineer**
- Keywords: ML, machine learning, AI, deep learning, NLP
- Tech: TensorFlow, PyTorch, scikit-learn, model deployment
- Focus: ML models, training, inference, MLOps

**Mobile Engineer**
- Keywords: mobile, iOS, Android, React Native, Flutter
- Tech: Swift, Kotlin, React Native, Flutter
- Focus: Mobile applications

**Other/Specialized**
- Any role not fitting above categories
- Examples: Security Engineer, QA Engineer, Engineering Manager

### 2. Seniority Level

**Entry Level**
- Keywords: entry, graduate, 0-2 years, new grad
- Experience: 0-2 years
- Autonomy: Low, needs guidance

**Mid Level**
- Keywords: mid-level, 2-5 years, engineer II
- Experience: 2-5 years
- Autonomy: Moderate, can work independently on features

**Senior**
- Keywords: senior, 5-8 years, engineer III, technical lead
- Experience: 5-8 years
- Autonomy: High, can lead features and mentor

**Staff/Principal**
- Keywords: staff, principal, architect, 8+ years
- Experience: 8+ years
- Autonomy: Very high, strategic technical decisions

**Leadership/Management**
- Keywords: manager, director, VP, head of engineering
- Experience: Varies
- Focus: People management, team leadership

### 3. Company Type

**Startup (Early Stage)**
- Indicators: Seed to Series A, <50 employees
- Characteristics: High risk, high potential equity value
- Environment: Fast-paced, wearing multiple hats

**Startup (Growth Stage)**
- Indicators: Series B-C, 50-500 employees
- Characteristics: Scaling, more structure than early stage
- Environment: Fast growth, still evolving processes

**Mid-Size Company**
- Indicators: 500-5000 employees, may be profitable or late-stage
- Characteristics: Established processes, moderate stability
- Environment: Balance of innovation and structure

**Large Enterprise**
- Indicators: 5000+ employees, publicly traded or established
- Characteristics: High stability, extensive resources
- Environment: More bureaucracy, specialized roles

**Consultancy/Agency**
- Indicators: Client work, project-based
- Characteristics: Varied projects, multiple clients
- Environment: Fast context switching, diverse work

### 4. Work Location Type

**Fully Remote**
- Can work from anywhere
- No office requirement
- Async-first communication

**Remote-First**
- Primarily remote with optional office access
- Office available but not required
- Remote is the default

**Hybrid**
- Mix of remote and office
- Typically 2-3 days in office
- Office requirement exists

**Office-First/On-Site**
- Primarily or entirely in office
- Remote days minimal or by exception
- In-person is the default

**Flexible/Negotiable**
- Policy not clearly stated
- May be negotiable
- Unclear requirements

### 5. Employment Type

**Full-Time**
- Standard employment
- Benefits included
- Long-term position

**Contract**
- Fixed-term or project-based
- Typically W2 or corp-to-corp
- Limited or no benefits

**Part-Time**
- Less than full-time hours
- May or may not include benefits
- Reduced time commitment

**Internship**
- Temporary, learning-focused
- Often for students/recent grads
- Fixed duration

### 6. Domain/Industry

**Enterprise Software**
- B2B SaaS, enterprise tools
- Examples: CRM, project management, analytics

**Consumer/Social**
- B2C products, social platforms
- Examples: Social media, entertainment, lifestyle apps

**Fintech**
- Financial technology
- Examples: Payments, banking, investing, crypto

**Healthcare/Biotech**
- Health tech, medical software
- Examples: EHR, telemedicine, health tracking

**E-commerce/Marketplace**
- Online retail, marketplaces
- Examples: Shopping platforms, peer-to-peer markets

**Gaming**
- Video games, game platforms
- Examples: Game studios, game engines

**Developer Tools**
- Tools for developers
- Examples: IDEs, DevOps tools, APIs

**Infrastructure/Cloud**
- Cloud services, infrastructure
- Examples: Cloud providers, hosting, CDN

**EdTech**
- Education technology
- Examples: Learning platforms, course management

**Other**
- Industries not listed above

## Secondary Tags

### Technology Tags
Apply all relevant tags:
- `python`, `javascript`, `typescript`, `java`, `go`, `rust`, etc.
- `react`, `vue`, `angular`, `node`, `django`, `flask`, etc.
- `aws`, `gcp`, `azure`, `kubernetes`, `docker`, etc.
- `sql`, `postgresql`, `mongodb`, `redis`, etc.

### Special Characteristics
- `high-growth`: Rapidly growing company
- `well-funded`: Recently raised significant funding
- `remote-friendly`: Strong remote culture
- `open-source`: Company contributes to OSS
- `diverse-team`: Explicitly mentions diversity
- `learning-focused`: Emphasizes learning/development
- `equity-heavy`: Significant equity component
- `competitive-comp`: Above-market compensation
- `flexible-hours`: Flexible schedule mentioned
- `good-wlb`: Work-life balance emphasized

### Warning Tags
- `red-flag-culture`: Culture concerns from reviews
- `red-flag-comp`: Compensation concerns
- `red-flag-description`: Vague or problematic job description
- `high-turnover`: Evidence of high employee turnover
- `unrealistic-expectations`: Excessive requirements
- `buzzword-heavy`: Over-reliance on buzzwords

## Classification Rules

### Multi-Classification
- A role can have multiple primary classifications
- Example: "Full Stack Engineer" → Both `frontend` and `backend`
- Example: "Senior ML Engineer" → `machine-learning` + `senior`

### Ambiguity Resolution
- If role type is unclear, default to most general category
- If seniority is unclear from title, infer from years of experience
- If company type is unclear, research company on LinkedIn/Crunchbase

### Required vs. Optional Classifications
**Required** (Must classify):
- Role Type
- Seniority Level
- Company Type
- Work Location Type
- Employment Type

**Optional** (Classify if information available):
- Domain/Industry
- Technology Tags
- Special Characteristics
- Warning Tags

## Classification Process

### Step 1: Extract Signals
- Read job title
- Read job description
- Extract required skills
- Note company name

### Step 2: Primary Classification
- Classify role type based on keywords and responsibilities
- Determine seniority from title and experience requirements
- Research company to determine company type
- Identify work location policy
- Confirm employment type

### Step 3: Add Tags
- Add all relevant technology tags
- Add special characteristic tags based on description
- Add warning tags if red flags identified

### Step 4: Validate
- Ensure all required classifications are present
- Check for contradictions
- Verify classification makes sense holistically

## Output Format

```json
{
  "role_type": ["backend", "full-stack"],
  "seniority": "senior",
  "company_type": "startup-growth",
  "work_location": "fully-remote",
  "employment_type": "full-time",
  "domain": "fintech",
  "tech_tags": ["python", "react", "aws", "postgresql"],
  "special_tags": ["high-growth", "well-funded", "competitive-comp"],
  "warning_tags": []
}
```

## Filtering Rules

### Auto-Include Criteria
- `seniority` matches target level (senior)
- `work_location` is `fully-remote` or `remote-first`
- `role_type` matches interests
- No critical `warning_tags`

### Auto-Exclude Criteria
- `seniority` = `entry-level` (if seeking senior roles)
- `work_location` = `office-first` AND not in preferred city
- `employment_type` = `contract` OR `internship` (if seeking full-time)
- Has `red-flag-culture` or `red-flag-comp` warning tags
- Required technologies completely mismatched

### Maybe-Include Criteria
- One warning tag but otherwise good match
- Seniority slightly mismatched but interesting role
- Hybrid role in preferred location
- Some technology overlap but not complete

## Classification Quality Metrics

### Accuracy
- Target: 95%+ accurate primary classifications
- Validate by manual spot-checks
- Re-classify if initial classification was wrong

### Completeness
- Target: 100% of required fields populated
- Target: 80%+ of optional fields populated
- Track missing data to improve extraction

### Consistency
- Same role types should be classified similarly
- Use classification history to improve consistency
- Regular audits of classification decisions

## Maintenance

### Weekly
- Review classifications from past week
- Identify misclassified roles
- Update rules if patterns emerge

### Monthly
- Analyze distribution of classifications
- Adjust filters if too many/few jobs getting through
- Update technology tags with new frameworks

### Quarterly
- Review entire classification taxonomy
- Add new categories if needed
- Remove unused categories
- Update based on job market trends

## Examples

### Example 1: Clear Classification
```
Title: Senior Backend Engineer
Company: FinanceApp (Series B, 150 employees)
Location: Remote (US)
Description: Build scalable APIs using Python/Django...

Classification:
- role_type: ["backend"]
- seniority: "senior"
- company_type: "startup-growth"
- work_location: "fully-remote"
- employment_type: "full-time"
- domain: "fintech"
- tech_tags: ["python", "django", "aws"]
```

### Example 2: Ambiguous Classification
```
Title: Software Engineer
Company: TechCorp
Location: Hybrid
Description: Work on our platform using modern technologies...

Classification:
- role_type: ["full-stack"]  # Generic title, assume full-stack
- seniority: "mid-level"     # No indicators, default to mid
- company_type: "mid-size"   # Research shows 2000 employees
- work_location: "hybrid"
- employment_type: "full-time"
- domain: "enterprise-software"
- tech_tags: []              # No specific tech mentioned
- warning_tags: ["red-flag-description"]  # Too vague
```

### Example 3: Multiple Classifications
```
Title: Staff Full Stack Engineer (ML Focus)
Company: AIStartup
Location: Remote
Description: Lead development of ML-powered features...

Classification:
- role_type: ["full-stack", "machine-learning"]
- seniority: "staff"
- company_type: "startup-early"
- work_location: "fully-remote"
- employment_type: "full-time"
- domain: "enterprise-software"
- tech_tags: ["python", "react", "tensorflow", "aws"]
- special_tags: ["well-funded", "high-growth"]
```

## Notes
- Classification enables smart filtering and prioritization
- Good classification improves job search efficiency significantly
- Tune rules based on false positives/negatives
- Keep taxonomy updated with market trends
