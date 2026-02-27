import os
import json
import glob

def get_bookmarks_from_file(file_path, browser_name):
    if not os.path.exists(file_path):
        return []
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
    except Exception as e:
        print(f"Error reading {file_path}: {e}")
        return []

    bookmarks = []

    def parse_node(node, folder_path=""):
        if node.get('type') == 'url':
            bookmarks.append({
                'name': node.get('name'),
                'url': node.get('url'),
                'folder': folder_path,
                'browser': browser_name
            })
        elif node.get('type') == 'folder':
            children = node.get('children', [])
            new_folder_path = f"{folder_path}/{node.get('name')}" if folder_path else node.get('name')
            for child in children:
                parse_node(child, new_folder_path)

    # Browser JSON structure: roots are usually 'bookmark_bar', 'other', 'synced'
    roots = data.get('roots', {})
    for root_key in roots:
        parse_node(roots[root_key], folder_path=root_key)

    return bookmarks

def main():
    all_bookmarks = []
    
    # Common browser data paths
    local_app_data = os.environ.get('LOCALAPPDATA')
    
    # Check multiple profiles
    search_patterns = [
        # Chrome
        (os.path.join(local_app_data, 'Google', 'Chrome', 'User Data', '*', 'Bookmarks'), 'Chrome'),
        # Edge
        (os.path.join(local_app_data, 'Microsoft', 'Edge', 'User Data', '*', 'Bookmarks'), 'Edge'),
    ]

    for pattern, browser in search_patterns:
        files = glob.glob(pattern)
        for f in files:
            # We only care about root Bookmarks file, not .bak files usually
            if 'System Profile' in f: continue
            print(f"Extracting from {browser}: {f}")
            all_bookmarks.extend(get_bookmarks_from_file(f, browser))

    base_dir = os.path.dirname(os.path.abspath(__file__))
    # Output to the sibling 'dashboard' folder
    output_file = os.path.join(base_dir, '..', 'dashboard', 'bookmarks.js')
    
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write('const bookmarkData = ')
        json.dump(all_bookmarks, f, indent=4)
        f.write(';')
    
    print(f"Extracted {len(all_bookmarks)} bookmarks to {output_file}")

if __name__ == "__main__":
    main()
