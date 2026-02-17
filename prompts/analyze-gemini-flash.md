# Analysis Instructions

## Rig Setup
The environment has been pre-configured with the following tools and scripts based on `hank.json` rig setup:

-   **Scripts**:
    -   `scripts/ocr_extract.py`: A Python script to extract text and metadata from images using OCR.
    -   `scripts/requirements.txt`: Python dependencies (installed).
    -   `scripts/test/run_test.py`: Test runner for the OCR script.

-   **Environment**:
    -   A virtual environment is available at `venv/`.
    -   Use `venv/bin/python3` to run python scripts to ensure dependencies (`pytesseract`, `Pillow`) are available.

## Analysis Steps

Please execute the following steps to analyze the provided data:

1.  **Setup and Verify Environment**:
    -   Initialize the virtual environment and install dependencies.
    -   Run the test suite to ensure the environment is correctly configured.
    -   Commands:
        ```bash
        # Create venv if it doesn't exist
        python3 -m venv venv || true
        
        # Activate text (or use venv/bin/python3 directly)
        source venv/bin/activate
        
        # Install requirements
        pip3 install -r scripts/requirements.txt
        
        # Make scripts executable
        chmod +x scripts/test/run_test.py scripts/ocr_extract.py
        
        # Run verification, just make sure it prints out PASS
        python3 scripts/test/run_test.py
        ```

2.  **Extract Data from Image**:
    -   A copy of the image file `data/example.png` is provided in the workspace.
    -   Run the OCR extraction script on this image.
    -   Command: `rig-files/scripts/venv/bin/python3 scripts/ocr_extract.py data/example.png notes/data/example_metadata.json`
        ```
    -   This will produce a JSON file containing the extracted text and metadata (character frequency, etc.).
    -   Copy the output a files in `notes/data/example_metadata.json

## Notes

-   **Relative Paths**: Always use relative paths for file access (e.g., `data/example.png`, `notes/data/`).
-   **Output Directory**: Ensure you write all analysis outputs to `notes/data/`. You may need to create this directory if it does not exist (`mkdir -p notes/data`).
