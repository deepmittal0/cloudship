-- Evaluate release readiness from CI evidence.
SELECT release,CASE WHEN tests_failed=0 AND critical_findings=0 THEN 'ready' ELSE 'hold' END AS decision
FROM observations
ORDER BY release;
