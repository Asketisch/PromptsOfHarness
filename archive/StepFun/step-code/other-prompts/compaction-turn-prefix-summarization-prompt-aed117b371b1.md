The messages above are the PREFIX of a single turn that was too large to keep in context. The most recent part of the turn (the suffix) is retained verbatim; your summary replaces only this prefix and is read together with the retained suffix.

Produce a structured handoff summary of the prefix so the next model instance can understand the retained suffix and finish the turn. Scope every section to this turn's prefix; use "(none)" where the prefix has nothing to report.

Use this EXACT format:

${SUMMARY_FORMAT}

${SUMMARY_DETAIL_RULES}