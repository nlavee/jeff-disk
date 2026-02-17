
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

    # Load Templates (assuming that they have been copied in rig setup).
    try:
        with open('report_templates/index.html', 'r') as f:
            index_template = f.read()
        
        with open('report_templates/solution_item.html', 'r') as f:
            item_template = f.read()

    except Exception as e:
        print(f"Error loading templates: {e}")
        # Fallback or exit
        return

    # Generate Solution Items HTML
    solution_items_html = ""
    for sol in solution:
        confidence = sol.get('confidence', 'Unknown')
        method = sol.get('method_used', 'Unknown')
        reasoning = sol.get('reasoning', 'No reasoning provided')
        message = sol.get('decoded_message', 'No message decoded')

        solution_items_html += item_template.format(
            method=html.escape(method),
            confidence=html.escape(str(confidence)),
            message=html.escape(message),
            reasoning=html.escape(reasoning)
        )
        solution_items_html += "\n"

    # Fill Main Template
    metadata_text = html.escape(metadata.get('full_text', 'N/A')[:500])
    
    final_html = index_template.replace(
        '{metadata_text_preview}', metadata_text
    ).replace(
        '{solution_items}', solution_items_html
    )

    with open(output_path, 'w') as f:
        f.write(final_html)
    
    print(f"Report generated at {output_path}")

if __name__ == "__main__":
    generate_report()
