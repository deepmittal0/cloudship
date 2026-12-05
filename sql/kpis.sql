SELECT
    count(*) AS "Builds evaluated",
    sum(decision='ready') AS "Ready to deploy",
    sum(decision='hold') AS "Held for review"
FROM result;
