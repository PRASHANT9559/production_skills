# Project context template

Copy into the audit workspace and fill the known values. AUTO means discover from project evidence and record assumptions; it does not grant permission for outside access. Bracketed fields are template placeholders, not project facts.

```yaml
PROJECT_NAME: AUTO
PROJECT_PURPOSE: AUTO
PROJECT_TYPE: AUTO
PROJECT_ROOT: AUTO
LANGUAGES_FRAMEWORKS: AUTO
TARGET_PLATFORMS: AUTO
COMPLETION_ESTIMATE: AUTO
REQUIREMENTS_SOURCES: AUTO
AUDIT_SCOPE: whole repository
EXCLUDED_PATHS: AUTO # enumerate patterns, counts and reasons
DOMAIN_PACKS: AUTO # A-T
CRITICAL_RULES:
  - No fake, simulated or invented data presented as real
  - AUTO # additional user-specific requirements
DEPLOYMENT_MODEL: AUTO
OFFLINE_REQUIREMENT: AUTO
DATA_AUTHENTICITY_REQUIREMENT: AUTO
PERFORMANCE_BUDGETS: AUTO # device, workloads, latency, memory, package size, energy, expected capacity
SECURITY_PRIVACY_CONSTRAINTS: AUTO
ALLOWED_TEST_ENVIRONMENTS: AUTO # disposable/local, never production by default
ALLOWED_NETWORK_ACTIONS: none unless authorized
APPROVAL_REQUIRED_FOR: source changes, dependency changes, external side effects, production tests/deployment, sensitive data
AGENT_MODE: AUTO # single | multi-agent
MAX_WORKERS: AUTO # default architecture supports five specialist roles
MODE: AUDIT_ONLY
AUDIT_WORKSPACE: .production-audit/
OUTPUT_FILE: production_audit.md
```

## Profile summary (agent fills)

- Snapshot, dirty state/pre-existing changes, build/toolchain versions:
- Architecture and components (as observed):
- Entry points and data flow:
- Data sources/stores, identity, auth and permissions:
- Runtime integrations, network, feature flags:
- Testing, CI, deployment:
- In-scope path count; exclusions; language/approximate lines:
- Active packs and reasons:
- Requirements vs observed implementation discrepancies:
- Baseline budgets and acceptance criteria (source and assumed/verified):
- Assumptions/unresolved questions, environmental limitations:
