# oresreverter
Automatic reverter based on ORES scores for Wikipedia

## Block report placement

Set `report_placement` in the bot's JSON configuration to choose where a new
block report goes on the noticeboard. User talk page warnings are unchanged.

- `"bottom"` (default) appends the report.
- `"top"` places it above all existing content.
- `"before_first_section"` keeps the page introduction above the report and
  inserts it before the first heading. If there are no headings, it appends
  the report.

For a noticeboard with a header followed by discussion sections, use
`"report_placement": "before_first_section"`. No specific header template is
required.
