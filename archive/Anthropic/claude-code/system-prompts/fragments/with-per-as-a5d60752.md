<!--
source_module: "/$bunfs/root/chunk-jhxc1wyb.js"
ccVersion: "2.1.334"
expressions:
  - var_0: "y"
  - var_1: "R"
  - var_2: "z"
  - var_3: "v"
  - var_4: "oe"
  - var_5: "v"
  - var_6: "oe"
  - var_7: "oe"
  - var_8: "z"
  - var_9: "B"
  - var_10: "ye"
  - var_11: "ye"
  - var_12: "oe"
  - var_13: "oe"
  - var_14: "be"
  - var_15: "ce"
  - var_16: "M"
  - var_17: "ce"
  - var_18: "yt"
  - var_19: "M"
-->

    WITH per AS (
      SELECT CASE WHEN ${var_0}::boolean THEN s.principal ELSE '' END AS principal,
             coalesce(member.rbac_group, '') AS rbac_group,
             CASE WHEN ${var_1}::boolean THEN s.period ELSE ${var_2} END AS day,
             round(sum(s.cents::numeric), 6) AS amount
      FROM spend s
      -- The groups held on the UTC day of the spend, as on 1P. The day before
      -- stands in for a request checked before midnight and metered after. The
      -- CASE keeps monthly and weekly keys from ever reaching the date cast.
      LEFT JOIN LATERAL (
        SELECT g.groups FROM principal_groups g
        WHERE (${var_3}::boolean OR ${var_4}::text[] IS NOT NULL)
          AND g.principal = s.principal
          AND g.day IN (s.period, to_char(
            CASE WHEN length(s.period) = 10 THEN s.period::date - 1 END,
            'YYYY-MM-DD'))
        ORDER BY g.day DESC LIMIT 1
      ) held ON true
      -- Also as on 1P: counted in full in each group when grouping, once when only
      -- filtering, and '' (null on the wire) where no group is recorded.
      LEFT JOIN LATERAL jsonb_array_elements_text(held.groups) AS member(rbac_group)
        ON ${var_5}::boolean
        AND (${var_6}::text[] IS NULL OR member.rbac_group = ANY(${var_7}::text[]))
      WHERE s.period >= ${var_8} AND s.period < ${var_9}
        AND length(s.period) = 10
        AND (${var_10}::text[] IS NULL OR s.principal = ANY(${var_11}::text[]))
        AND (${var_12}::text[] IS NULL OR held.groups ?| ${var_13}::text[])
      GROUP BY 1, 2, 3
    )
    SELECT per.principal, per.rbac_group, per.day, per.amount::text AS amount,
           e.email, e.name
    FROM per
    LEFT JOIN principal_emails e ON e.principal = per.principal
    WHERE ${var_14}::numeric IS NULL
       OR (${var_15}::int * replace(per.day, '-', '')::int,
           ${var_16}::int * per.amount, per.principal, per.rbac_group, per.day)
        > (${var_17}::int * replace(${var_18}::text, '-', '')::int,
           ${var_19}::int * ${var_20}::numeric, ${var_21}::text,
           ${var_22}::text, ${var_23}::text)
    ORDER BY ${var_24}::int * replace(per.day, '-', '')::int,
             ${var_25}::int * per.amount, per.principal, per.rbac_group, per.day
    LIMIT ${var_26}
