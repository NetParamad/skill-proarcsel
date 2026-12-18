# Structure Examples

These are illustrative starting points, not fixed layouts. Adapt them to the selected tech stack and actual components; omit entries the project does not need.

## Monorepo

A **Monorepo** is a single Git repository that can hold multiple applications, services, shared packages, and infrastructure components:

```text
project/
├── apps/
│   ├── web/
│   └── admin/
├── services/                  # deployable backend services
│   └── api/
├── packages/                  # shared libraries and contracts used by apps/services
│   └── contracts/
└── infra/
```

## Polyrepo

A **Polyrepo** uses separate Git repositories, one for each independently managed application, service, shared package, or infrastructure component:

```text
project-web/
project-admin/
project-api/
project-contracts/
project-infra/
```
