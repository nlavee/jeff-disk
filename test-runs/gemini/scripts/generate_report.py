
import json
import os
import html
import sys

def generate_report():
    # Paths (relative to project root where script runs)
    metadata_path = 'notes/data/example_metadata.json'
    solution_path = 'decoded/example_solution.json'
    output_path = 'report/index.html'
    
    # Ensure report directory exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    # Load Data
    metadata = {}
    if os.path.exists(metadata_path):
        try:
            with open(metadata_path, 'r') as f:
                metadata = json.load(f)
        except Exception as e:
            print(f"Warning: Could not read metadata: {e}")

    solution = []
    if os.path.exists(solution_path):
        try:
            with open(solution_path, 'r') as f:
                data = json.load(f)
                if isinstance(data, list):
                    solution = data
                else:
                    solution = [data]
        except Exception as e:
            print(f"Warning: Could not read solution: {e}")
            solution = [{"decoded_message": "Error reading solution file.", "error": str(e)}]
    else:
        solution = [{"decoded_message": "No solution file found."}]

    # HTML Template
    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Decoding Report</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap" rel="stylesheet">
    <style>
        :root {{
            --bg-color: #f8f9fa;
            --card-bg: #ffffff;
            --text-color: #212529;
            --accent-color: #3b82f6;
            --border-color: #e9ecef;
        }}
        body {{
            font-family: 'Inter', sans-serif;
            background-color: var(--bg-color);
            color: var(--text-color);
            margin: 0;
            padding: 20px;
            display: flex;
            flex-direction: column;
            height: 100vh;
            box-sizing: border-box;
        }}
        h1 {{ margin-bottom: 20px; }}
        .container {{
            display: flex;
            flex: 1;
            gap: 20px;
            overflow: hidden;
        }}
        .panel {{
            flex: 1;
            background: var(--card-bg);
            border-radius: 12px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.05);
            display: flex;
            flex-direction: column;
            overflow: hidden;
            border: 1px solid var(--border-color);
        }}
        .panel-header {{
            padding: 15px 20px;
            border-bottom: 1px solid var(--border-color);
            background: #f1f3f5;
            font-weight: 600;
        }}
        .panel-content {{
            padding: 20px;
            overflow-y: auto;
            flex: 1;
        }}
        img.evidence {{
            max-width: 100%;
            height: auto;
            border-radius: 8px;
            border: 1px solid var(--border-color);
        }}
        .metric-card {{
            background: #f8f9fa;
            padding: 10px;
            border-radius: 6px;
            margin-bottom: 10px;
            border: 1px solid var(--border-color);
        }}
        .solution-item {{
            margin-bottom: 25px;
            padding-bottom: 25px;
            border-bottom: 1px solid var(--border-color);
        }}
        .solution-item:last-child {{ border-bottom: none; }}
        .label {{
            font-size: 0.85em;
            color: #6c757d;
            text-transform: uppercase;
            letter-spacing: 0.5px;
            margin-bottom: 4px;
        }}
        .value {{
            font-size: 1.1em;
            margin-bottom: 10px;
            white-space: pre-wrap;
        }}
        .decoded-text {{
            font-family: 'Courier New', monospace;
            background: #eef2ff;
            padding: 15px;
            border-radius: 6px;
            border-left: 4px solid var(--accent-color);
        }}
        @media (max-width: 768px) {{
            .container {{ flex-direction: column; }}
            body {{ height: auto; }}
        }}
    </style>
</head>
<body>
    <h1>Decoding Analysis Report</h1>
    
    <div class="container">
        <!-- Left Panel: Evidence -->
        <div class="panel">
            <div class="panel-header">Original Evidence</div>
            <div class="panel-content">
                <img src="../data/example_1.png" alt="Original Encoded Image" class="evidence">
                
                <div style="margin-top: 20px;">
                    <h3>Extracted Metadata</h3>
                    
                    <div class="metric-card">
                        <div class="label">Text (OCR)</div>
                        <div class="value" style="font-size: 0.9em;">{html.escape(metadata.get('full_text', 'N/A')[:500])}...</div>
                    </div>
                </div>
            </div>
        </div>

        <!-- Right Panel: Solution -->
        <div class="panel">
            <div class="panel-header">Decoded Solution</div>
            <div class="panel-content">
"""

    for idx, sol in enumerate(solution):
        confidence = sol.get('confidence', 'Unknown')
        method = sol.get('method_used', 'Unknown')
        reasoning = sol.get('reasoning', 'No reasoning provided')
        message = sol.get('decoded_message', 'No message decoded')

        html_content += f"""
                <div class="solution-item">
                    <div class="label">Method Used</div>
                    <div class="value"><strong>{html.escape(method)}</strong> (Confidence: {html.escape(confidence)})</div>

                    <div class="label">Decoded Message</div>
                    <div class="value decoded-text">{html.escape(message)}</div>

                    <div class="label">Reasoning</div>
                    <div class="value">{html.escape(reasoning)}</div>
                </div>
"""

    html_content += """
            </div>
        </div>
    </div>
</body>
</html>
"""

    with open(output_path, 'w') as f:
        f.write(html_content)
    
    print(f"Report generated at {output_path}")

if __name__ == "__main__":
    generate_report()
