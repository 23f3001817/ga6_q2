# GA6 Q2: the chart without a CSV

An AI agent reads the exact revenue for 12 dates (D01 to D12) from a chart
shown in the browser, because no CSV is provided. It publishes them here as
`report.json` and submits a permalink to that file.

Files:
- `report.json`: `{"assignment": "<ID shown on the chart>", "values": {"D01": 0, ..., "D12": 0}}`
- `extract.txt`: step-by-step instructions another agent can follow
- `finish.py`: validates the 12 values, commits, pushes and prints the
  commit-pinned permalink

No sign-in links, access keys or emails are stored in this repository.
