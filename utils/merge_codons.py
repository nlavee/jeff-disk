
import json
import os

def merge_codons():
    # Paths
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    template_path = os.path.join(base_dir, 'hank_template.json')
    output_path = os.path.join(base_dir, 'hank.json')

    print(f"Base dir: {base_dir}")

    # Read template
    try:
        with open(template_path, 'r') as f:
            hank_config = json.load(f)
    except FileNotFoundError:
        print(f"Error: Template file not found at {template_path}")
        return

    def expand_codons(item_list):
        expanded_list = []
        for item in item_list:
            # Check if item is a string pointer to a file
            if isinstance(item, str) and item.endswith('.json'):
                # Resolve relative path from base_dir
                if item.startswith('./'):
                    item_path = os.path.join(base_dir, item[2:])
                else:
                    item_path = os.path.join(base_dir, item)
                
                try:
                    with open(item_path, 'r') as f:
                        codon_data = json.load(f)
                        # Recursively check for nested codons (e.g. in loops)
                        if 'codons' in codon_data and isinstance(codon_data['codons'], list):
                             codon_data['codons'] = expand_codons(codon_data['codons'])
                        
                        expanded_list.append(codon_data)
                        print(f"Expanded pointer: {item} -> Merged content")
                except Exception as e:
                    print(f"Error reading referenced file {item} at {item_path}: {e}")
            elif isinstance(item, dict):
                # Check for nested codons in the dictionary (e.g. Loop codon)
                if 'codons' in item and isinstance(item['codons'], list):
                     item['codons'] = expand_codons(item['codons'])
                expanded_list.append(item)
            else:
                # Keep other items as is
                expanded_list.append(item)
        return expanded_list

    hank_config['hank'] = expand_codons(hank_config.get('hank', []))

    # Write output
    with open(output_path, 'w') as f:
        json.dump(hank_config, f, indent=2)
    
    print(f"Successfully generated {output_path}")

if __name__ == "__main__":
    merge_codons()
