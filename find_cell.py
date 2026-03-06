import json
import sys

def find_cell(nb_path, search_str):
    with open(nb_path, 'r', encoding='utf-8') as f:
        nb = json.load(f)
    
    print(f"Total Cells: {len(nb.get('cells', []))}")
    for i, cell in enumerate(nb.get('cells', [])):
        if cell.get('cell_type') == 'code':
            source = "".join(cell.get('source', []))
            print(f"Cell Index {i}: {source[:100]}...")

if __name__ == "__main__":
    find_cell(sys.argv[1], sys.argv[2])
