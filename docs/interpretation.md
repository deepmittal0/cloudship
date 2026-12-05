# Reading the results

Only build-101 satisfies both quality gates. The container can be deployed locally and checked through /health.

## Metric definitions

- **Builds evaluated** uses `count(*)`.
- **Ready to deploy** uses `sum(decision='ready')`.
- **Held for review** uses `sum(decision='hold')`.
