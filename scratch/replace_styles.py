import re

with open('style.css', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace .menu-card
content = re.sub(
    r'\.menu-card\s*\{[^}]+\}',
    '.menu-card {\n    background-color: #e8e2d6;\n    background-image: url("data:image/svg+xml,%3Csvg viewBox=\'0 0 200 200\' xmlns=\'http://www.w3.org/2000/svg\'%3E%3Cfilter id=\'noiseFilter\'%3E%3CfeTurbulence type=\'fractalNoise\' baseFrequency=\'0.85\' numOctaves=\'3\' stitchTiles=\'stitch\'/%3E%3C/filter%3E%3Crect width=\'100%25\' height=\'100%25\' filter=\'url(%23noiseFilter)\' opacity=\'0.06\'/%3E%3C/svg%3E");\n    border-radius: 20px;\n    padding: 32px 24px;\n    position: relative;\n    overflow: hidden;\n    margin-bottom: 24px;\n    box-shadow: 0 4px 12px rgba(0,0,0,0.08);\n}',
    content
)

# Replace .menu-card-watermark
content = re.sub(
    r'\.menu-card-watermark\s*\{[^}]+\}',
    '.menu-card-watermark {\n    display: none;\n}',
    content
)

# Replace .menu-card-watermark svg
content = re.sub(
    r'\.menu-card-watermark\s+svg\s*\{[^}]+\}',
    '.menu-card-watermark svg {\n    display: none;\n}',
    content
)

with open('style.css', 'w', encoding='utf-8') as f:
    f.write(content)

print("Replacement done.")
