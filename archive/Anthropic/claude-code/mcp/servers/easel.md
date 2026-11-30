# MCP Server: `easel`

### easel
Tools registered by the cc-plugin-easel plugin through $.tool.register.

#### `mcp__easel__chart`

Draws one chart from data you already have, and answers with what was read, drawn and left out. The person sees the chart, not this answer: tell them the headline number and pass on the "note:" lines.  
The data is a table under 64 KiB: JSON records, CSV, TSV, a markdown or SQL table, aligned shell output. Name x and y. You may leave them out where there is one way to read it: metric results from Prometheus, Grafana and Datadog (these may be charted unasked), one column of times beside nothing but numbers, or beside one column of names too where the times repeat, or one column of names beside one of numbers (bars). Nothing is guessed: a call that leaves a choice open is refused with the columns that were found, so call again. Rows are not counted or put in buckets of time: pass counts. Times are read as ISO 8601 (2026-09-07, 2026-W37), epoch numbers, "7 Sep 2026" or "Sep 7, 2026".  
It reads no file, and no result that the host cut or saved to a file: query less. A file that a tool read comes with a number before each line: pass its rows as data, without the numbers.

```yaml
{
  "type": "object",
  "properties": {
    "data": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "array",
          "items": {
            "type": "object"
          }
        }
      ],
      "description": "Leave it out to chart the tool result just before this call, as it is: do not type a result again. Where it holds several tables, x and y pick the one with those columns. Or the id of an earlier result, as a refusal lists them. Or the table itself, as records or as text, only for numbers no tool returned."
    },
    "x": {
      "type": "string",
      "description": "the column along the chart: times, or the categories of bars"
    },
    "form": {
      "enum": [
        "line",
        "columns",
        "bars",
        "sparks",
        "share"
      ],
      "description": "if left out, a line over times and bars over names. line, columns and sparks need times in x: over names they are drawn as bars. columns stand on zero, one per day, month or other even step. sparks are a small row for each series, on one scale: for many series. bars are horizontal, one per category. share is the parts of a whole as one bar, what a pie shows: its values are summed"
    },
    "y": {
      "type": "array",
      "items": {
        "type": "string"
      },
      "description": "the value columns. Lines share a plot where they have one unit and their largest values are within 10 times of each other, columns only where they stack. 3 plots at most, and the rest are named"
    },
    "by": {
      "type": "array",
      "items": {
        "type": "string"
      },
      "description": "columns that split the rows into series. With combine and no by, nothing is split"
    },
    "combine": {
      "enum": [
        "sum",
        "mean",
        "max",
        "min"
      ],
      "description": "how rows that share an x, and a series, become one. "sum" also says the values add, which turns on totals and shares, and stacks columns"
    },
    "top": {
      "type": "integer",
      "minimum": 1,
      "description": "how many to draw: 24 bars if left out and 40 at most, 8 lines at most, 24 sparks and 40 at most, 8 parts of a share beside one for the rest, 4 series of columns where they stack, else 3. The largest are kept, largest first, and the rest are counted"
    },
    "unit": {
      "type": "string",
      "description": "ms, KB, %, $: what bare numbers are in. Values that carry a unit keep it"
    },
    "zone": {
      "enum": [
        "utc",
        "local"
      ],
      "description": "the zone that times are shown in, utc if left out. Times that name no zone are shown as written"
    },
    "log": {
      "type": "boolean",
      "description": "a log scale, for lines. Values at or below zero are counted and left out"
    },
    "marks": {
      "type": "array",
      "maxItems": 12,
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": [
          "at"
        ],
        "properties": {
          "at": {
            "type": "string",
            "description": "a time, spelled as in x"
          },
          "label": {
            "type": "string",
            "description": "short"
          }
        }
      },
      "description": "events on a chart over time, 12 at most: a rule and a label each. One outside the times drawn is said instead"
    },
    "title": {
      "type": "string",
      "description": "short"
    }
  },
  "additionalProperties": false
}
```
