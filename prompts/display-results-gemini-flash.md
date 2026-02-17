# Display Results

## Context
You have successfully analyzed, hypothesized, and decoded a message from an image.
Now you need to present the results in a user-friendly format.

You have access to:
-   **Left/Top**: Display the Original Image (reference `../data/example.png` - assuming the report is in `report/` and data is in `data/`, relative path is `data/example.png`).
2.  **Extracted Metadata**: `notes/data/example_metadata.json`
3.  **Decoded Solution**: `decoded/example_solution.json`

## Goal
Create a single-file HTML web application that visualizes the decoding process and results.

## Instructions
13.  **Generate Report**:
    -   Run the Python script `scripts/generate_report.py`.
    -   This script uses HTML templates from the `report_templates/` directory to generate the final `output/index.html`.
    -   Command:
        ```bash
        venv/bin/python3 scripts/generate_report.py
        ```
This script will read the checkpointed data and valid solution files, and generate `output/index.html`.

2.  **Verify**:
    -   Check that `output/index.html` was created.
