# MCP Server: `visualize`

#### `mcp__visualize__read_me`

Returns required context for show_widget (CSS variables, colors, typography, layout rules, examples). Call before your first show_widget call. Call again later if you need a different module. Do NOT mention or narrate this call to the user — it is an internal setup step. Call it silently and proceed directly to the visualization in your response.

```yaml
{
  "type": "object",
  "properties": {
    "modules": {
      "type": "array",
      "items": {
        "type": "string",
        "enum": [
          "diagram",
          "mockup",
          "interactive",
          "data_viz",
          "art",
          "chart",
          "elicitation"
        ]
      },
      "description": "Which module(s) to load. Pick all that fit."
    },
    "platform": {
      "type": "string",
      "enum": [
        "mobile",
        "desktop",
        "unknown"
      ],
      "description": "The client platform the widget will render on. Pass 'mobile' when your system prompt indicates a mobile client (narrow ~380px viewport) so SVG viewBox and layout guidance are sized accordingly; otherwise pass 'desktop'. Defaults to 'unknown' (desktop sizing)."
    }
  },
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__visualize__show_widget`

Show visual content — SVG graphics, diagrams, charts, or interactive HTML widgets — that renders inline alongside your text response.  
Use for flowcharts, architecture diagrams, dashboards, forms, calculators, data tables, games, illustrations, or any visual content.  
The code is auto-detected: starts with <svg = SVG mode, otherwise HTML mode.  
A global sendPrompt(text) function is available — on the user's click it puts the text in their message box, and they send it.  
IMPORTANT: Call read_me before your first show_widget call. Do NOT narrate or mention the read_me call to the user — call it silently, then respond as if you went straight to building the visualization.

```yaml
{
  "type": "object",
  "properties": {
    "title": {
      "description": "Short snake_case identifier for this visual. Must be specific and disambiguating — if the conversation has multiple visuals, this title alone should tell you which one is being referenced (e.g. 'q4_revenue_by_product_line' not 'chart', 'oauth_login_flow' not 'diagram'). Also used as the download filename, so no spaces or special characters.",
      "type": "string"
    },
    "widget_code": {
      "description": "SVG or HTML code to render. For SVG: raw SVG code starting with <svg> tag, colors and sizes as read_me says. Example: <svg viewBox="0 0 W H" xmlns="http://www.w3.org/2000/svg">...</svg>. For HTML: raw HTML content to render, do NOT include DOCTYPE, <html>, <head>, or <body> tags. Use CSS variables for theming. Keep background transparent and avoid top-level side padding. Scripts are supported but execute after streaming completes.",
      "type": "string"
    }
  },
  "required": [
    "title",
    "widget_code"
  ],
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```
