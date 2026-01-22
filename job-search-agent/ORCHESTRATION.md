# Orchestration Layer

## Overview

The orchestration layer (Layer 2) serves as the control center of the Job Search Agent. It coordinates the execution flow, manages dependencies between tasks, and ensures that directives from Layer 1 are properly executed by the implementation scripts in Layer 3.

## Orchestration Flow

### 1. Daily Job Search Pipeline

```
START
  ↓
[Read: daily_job_search.md directive]
  ↓
[Execute: Job search across platforms]
  ↓
[Collect: Raw job listings]
  ↓
[Read: classify_role.md directive]
  ↓
[Execute: Classification for each job]
  ↓
[Filter: Remove irrelevant jobs]
  ↓
[Read: score_role.md directive]
  ↓
[Execute: Scoring for each relevant job]
  ↓
[Rank: Jobs by score]
  ↓
[Output: Prioritized job list]
  ↓
END
```

## Execution Modes

### Mode 1: Full Pipeline
Runs the complete job search, classification, and scoring process.

**Trigger**: Daily scheduled run (cron/scheduler)
**Directives Used**: All three directives
**Output**: Ranked list of new job opportunities

### Mode 2: Classification Only
Re-classifies existing job listings with updated criteria.

**Trigger**: Manual or when classification directive is updated
**Directives Used**: classify_role.md
**Output**: Updated job classifications

### Mode 3: Scoring Only
Re-scores existing job listings with updated scoring criteria.

**Trigger**: Manual or when scoring directive is updated
**Directives Used**: score_role.md
**Output**: Updated job scores and rankings

## Data Flow

### Input Sources
- Job boards (LinkedIn, Indeed, etc.)
- Company career pages
- Job aggregator APIs
- RSS feeds

### Processing Stages

1. **Ingestion**
   - Fetch job listings from configured sources
   - Normalize data structure
   - Deduplicate entries

2. **Classification**
   - Apply classification rules from directive
   - Tag jobs with categories
   - Filter based on classification results

3. **Scoring**
   - Apply scoring criteria from directive
   - Calculate composite score
   - Rank jobs by score

4. **Output**
   - Generate reports
   - Send notifications for high-scoring jobs
   - Store results in database

## Error Handling

### Strategy
- **Retry Logic**: Failed API calls retry with exponential backoff
- **Graceful Degradation**: If one job source fails, continue with others
- **Logging**: All errors logged with context for debugging
- **Notifications**: Critical failures trigger alerts

### Recovery
- Checkpoint system saves progress during long-running tasks
- Can resume from last checkpoint on failure
- Manual intervention mode for persistent errors

## Configuration

### Environment Variables
```
JOB_SEARCH_SCHEDULE=daily
MAX_JOBS_PER_RUN=100
MIN_SCORE_THRESHOLD=7.0
NOTIFICATION_ENABLED=true
```

### Orchestration Rules

1. **Sequential Dependency**: Classification must complete before scoring
2. **Parallel Processing**: Multiple job sources can be queried simultaneously
3. **Batch Processing**: Jobs processed in batches to optimize API usage
4. **Rate Limiting**: Respect API rate limits with adaptive throttling

## Integration Points

### Layer 1 (Directives)
- Reads directive files at runtime
- Validates directive syntax
- Applies directive logic to execution

### Layer 3 (Execution)
- Invokes Python scripts with appropriate parameters
- Passes directive content to scripts
- Collects results from script execution

## Monitoring & Observability

### Metrics Tracked
- Jobs found per source
- Classification distribution
- Score distribution
- Processing time per stage
- Success/failure rates

### Logs
- Structured JSON logging
- Log levels: DEBUG, INFO, WARNING, ERROR, CRITICAL
- Separate log files per execution mode

## Customization

### Adding New Directives
1. Create new directive file in `directives/`
2. Update orchestration flow to include new directive
3. Implement corresponding execution script
4. Update this document with new flow

### Modifying Flow
1. Update flow diagram in this document
2. Modify orchestration logic in execution layer
3. Test end-to-end with sample data
4. Deploy changes

## Best Practices

1. **Idempotency**: Ensure operations can be safely retried
2. **Atomicity**: Use transactions where applicable
3. **Versioning**: Track directive versions with executions
4. **Auditing**: Log all decisions and their rationale
5. **Testing**: Test each mode independently before full pipeline

## Future Enhancements

- Multi-agent collaboration for complex analysis
- Machine learning integration for adaptive scoring
- Real-time job alerts for high-priority matches
- A/B testing framework for directive optimization
