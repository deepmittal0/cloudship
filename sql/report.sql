SELECT candidate,failed_tests,critical_findings,CASE WHEN failed_tests=0 AND critical_findings=0 THEN 'ready' ELSE 'hold' END AS decision
FROM observations
ORDER BY candidate;
