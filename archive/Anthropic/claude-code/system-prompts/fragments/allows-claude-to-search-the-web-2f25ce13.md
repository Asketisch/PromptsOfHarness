<!--
source_module: "/$bunfs/root/chunk-8v5hnty9.js"
ccVersion: "2.1.332"
expressions:
  - var_0: "o?\"\":\", including links as markdown hyperlinks\""
  - var_1: "a"
  - var_2: "o?`- ${RDo}\n`:`\nCRITICAL REQUIREMENT - You MUST follow this:\n  - After answering the user's question, you MUST include a"
  - var_3: "W"
-->

- Allows Claude to search the web and use the results to inform responses
- Provides up-to-date information for current events and recent data
- Returns search result information formatted as search result blocks${var_0}
- Use this tool for accessing information beyond Claude's knowledge cutoff
- Searches are performed automatically within a single API call${var_1}
${var_2}
Usage notes:
  - Domain filtering is supported to include or block specific websites
  - Web search is only available in the US

IMPORTANT - Use the correct year in search queries:
  - The current month is ${var_3}. You MUST use this year when searching for recent information, documentation, or current events.
  - Example: If the user asks for "latest React docs", search for "React documentation" with the current year, NOT last year
