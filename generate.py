import os

# Directory you want to list (e.g., 'files')
TARGET_DIR = "garbagecan"
OUTPUT_FILE = os.path.join(TARGET_DIR, "index.html")
README_FILE = os.path.join(TARGET_DIR, "README.txt")

def generate_listing():
    if not os.path.exists(TARGET_DIR):
        print(f"Directory '{TARGET_DIR}' does not exist.")
        return

    # Fetch files, skipping hidden files and index.html
    entries = sorted(os.listdir(TARGET_DIR))
    file_links = []
    
    for entry in entries:
        if entry.startswith(".") or entry == "index.html":
            continue
        
        full_path = os.path.join(TARGET_DIR, entry)
        display_name = entry + ("/" if os.path.isdir(full_path) else "")
        file_links.append(f'<li><a href="{entry}">{display_name}</a></li>')

    # Read README.txt if it exists
    readme_content = ""
    if os.path.exists(README_FILE):
        with open(README_FILE, "r", encoding="utf-8") as f:
            readme_content = f.read()

    # Build pure, lightweight HTML
    links_html = "\n        ".join(file_links) if file_links else "<li><em>(No files found)</em></li>"
    readme_html = f"<hr><pre>{readme_content}</pre>" if readme_content else ""

    html_template = f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>Index of /{TARGET_DIR}/</title>
</head>
<body>
    <h1>Index of /{TARGET_DIR}/</h1>
    <hr>
    <ul>
        <li><a href="../">../</a></li>
        {links_html}
    </ul>
    {readme_html}
</body>
</html>
"""

    # Write output to files/index.html
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(html_template)

    print(f"Successfully generated {OUTPUT_FILE}")

if __name__ == "__main__":
    generate_listing()
