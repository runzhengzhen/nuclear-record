# 💻 Command-line guide

[简体中文](cli.md) · **English**

Run `python3 nr.py --help` from the repository root. Core commands require Python 3.10+ and its standard library; OCR and image tools have their own requirements. Keep real reporting projects outside the public repository. CLI messages and generated template headings are currently in Chinese.

## 📂 Create or resume a project

```bash
python3 nr.py new /path/to/my-story --title 'My story'
python3 nr.py status /path/to/my-story
python3 nr.py handoff /path/to/my-story --done 'Checked sources' --next 'Continue unresolved checks in the current draft' --unresolved 'Items still to verify' --input 'Current local draft version'
```

`new` requires a directory that does not already exist; it refuses to overwrite a project. It creates numbered folders, blank templates with column headers, job configuration and `.nr/project.json`. The initial status is “not started.” Users record progress and supporting evidence; the tool does not infer that work has been approved.

The workspace includes templates for item-level coding, panel comparability and gaps, comment resolution, chart jobs and reviews, and six blank collaboration CSVs generated from the schema. See [research methods](../handbook/research-methods.md) for the fields and their use. These templates contain no real data, and the command does not read or migrate old workbooks.

`handoff` saves a separate, timestamped handoff note. It does not edit drafts or change the project stage. `status` reads only the specified directory, without scanning other projects.

## 🔎 Research and charts

```bash
python3 nr.py collect /path/to/source-list.json --output /path/to/new-snapshot
python3 nr.py check-data --observations /path/to/observations.csv --sources /path/to/sources.csv
python3 nr.py chart --data /path/to/chart-data.csv --output /path/to/chart.svg --title 'Chart title' --source-note 'Source and measurement definitions'
python3 nr.py preflight --job /path/to/chart-job.json
```

These commands call the tools in `toolkit/scripts/`; use `--help` for exact arguments. `collect` uses the network and fetches only the specified source list. The other commands do not collect sources automatically.

`chart` produces an editable SVG data layer. It supports only the groups `常设展` (permanent exhibitions) and `专题展` (thematic exhibitions), with integer counts from 1 to 5, and does not add brand assets automatically. Preserve those exact group labels in input CSVs. This demonstration accepts titles up to 30 characters and row labels up to 14 characters; longer text needs a custom layout. For other charts, an agent can [write SVG directly](../handbook/svg-and-code-charts.md). New workspace templates do not contain a completed observation dataset; prepare and verify the data for your task first.

For Adobe editing on macOS, the Illustrator runner requires an explicit application path:

```bash
ILLUSTRATOR_APP='/path/to/Illustrator.app' toolkit/scripts/run_illustrator_jsx.sh toolkit/scripts/import_svg_to_ai.jsx /path/to/chart-job.json
python3 nr.py preflight --job /path/to/chart-job.json --stage export
ILLUSTRATOR_APP='/path/to/Illustrator.app' toolkit/scripts/run_illustrator_jsx.sh toolkit/scripts/export_ai_to_png.jsx /path/to/chart-job.json
```

## 📦 Delivery manifest

```bash
python3 nr.py delivery /path/to/my-story 05_审阅与交付/AI/chart-v1.ai 05_审阅与交付/PNG/chart-v1.png --output 05_审阅与交付/delivery-v1.json
```

The Chinese directory name above is created by `new`; keep it as written. This command reads specified files and saves a separate manifest with hashes. It does not modify originals, upload files or create an archive. It rejects duplicate files, files or symbolic links outside the workspace, and existing output files. The manifest records that the tool has not verified the deliverables; factual review, visual review and user approval must be recorded separately.

`python3 nr.py doctor` reports tool locations and the Python version. It does not install dependencies, open applications or verify the current MCP connection or fonts. See [verification scope](verification.md) for the full limits.
