# Job Search Agent

A 3-layer autonomous agent architecture for intelligent job searching, classification, and role scoring.

## Overview

The Job Search Agent automates the process of finding, classifying, and scoring job opportunities based on your preferences and criteria. It uses a hierarchical 3-layer architecture to separate concerns and enable modular, maintainable automation.

## Architecture

The agent follows a 3-layer architecture pattern:

### Layer 1: Directives (Strategy Layer)
Contains high-level instructions and guidelines that define what the agent should do. These are human-readable markdown files that can be easily modified without touching code.

- **daily_job_search.md** - Instructions for the daily job search routine
- **score_role.md** - Criteria and methodology for scoring job opportunities
- **classify_role.md** - Rules for classifying and categorizing job roles

### Layer 2: Orchestration (Control Layer)
Coordinates the execution flow and manages how different directives are applied. See `ORCHESTRATION.md` for details on how the agent orchestrates tasks across the system.

### Layer 3: Execution (Implementation Layer)
Python scripts that implement the actual functionality. These scripts read directives from Layer 1 and execute tasks according to the orchestration rules from Layer 2.

## Directory Structure

```
job-search-agent/
├── directives/           # Layer 1: High-level instructions
│   ├── daily_job_search.md
│   ├── score_role.md
│   └── classify_role.md
├── execution/            # Layer 3: Python implementation scripts
├── ORCHESTRATION.md      # Layer 2: Orchestration rules and flow
└── README.md            # This file
```

## Benefits of 3-Layer Architecture

1. **Separation of Concerns**: Strategy, control, and implementation are clearly separated
2. **Maintainability**: Change directives without modifying code
3. **Flexibility**: Easy to add new directives or modify existing ones
4. **Clarity**: Human-readable directives make the agent's behavior transparent
5. **Modularity**: Each layer can be developed and tested independently

## Getting Started

1. Review and customize the directives in the `directives/` folder
2. Read `ORCHESTRATION.md` to understand the execution flow
3. Run the execution scripts from the `execution/` folder

## Use Cases

- Automated daily job searches across multiple platforms
- Intelligent filtering and classification of job postings
- Scoring roles based on custom criteria (salary, location, tech stack, etc.)
- Tracking and organizing job opportunities
- Reducing time spent on manual job hunting

## Next Steps

- [ ] Customize directives to match your job preferences
- [ ] Set up execution environment
- [ ] Configure job search platforms and APIs
- [ ] Run your first automated job search
