import argparse
import re
import os

def convert_markdown_to_html(markdown_text):
    # Headers
    markdown_text = re.sub(r'^\s*(#{1,6})\s*(.+?)\s*$', r'<h\1>\2</h\1>', markdown_text, flags=re.MULTILINE)

    # Bold and Italic
    markdown_text = re.sub(r'\*\*\*(.+?)\*\*\*', r'<b><i>\1</i></b>', markdown_text)
    markdown_text = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', markdown_text)
    markdown_text = re.sub(r'\*(.+?)\*', r'<i>\1</i>', markdown_text)

    # Lists
    markdown_text = re.sub(r'^\s*[-*+]\s+(.+?)\s*$', r'<ul><li>\1</li></ul>', markdown_text, flags=re.MULTILINE)
    markdown_text = re.sub(r'^\s*\d+\.\s+(.+?)\s*$', r'<ol><li>\1</li></ol>', markdown_text, flags=re.MULTILINE)

    # Links
    markdown_text = re.sub(r'\[(.+?)\]\((.+?)\)', r'<a href="\2">\1</a>', markdown_text)

    # Images
    markdown_text = re.sub(r'!\[(.+?)\]\((.+?)\)', r'<img src="\2" alt="\1"/>', markdown_text)

    # Code Blocks
    markdown_text = re.sub(r'```(.+?)```', r'<pre><code>\1</code></pre>', markdown_text, flags=re.DOTALL)

    # Inline Code
    markdown_text = re.sub(r'`(.+?)`', r'<code>\1</code>', markdown_text)

    # Horizontal Rules
    markdown_text = re.sub(r'^-{3,}$', r'<hr/>', markdown_text, flags=re.MULTILINE)

    # Blockquotes
    markdown_text = re.sub(r'^\s*>\s*(.+?)\s*$', r'<blockquote>\1</blockquote>', markdown_text, flags=re.MULTILINE)

    # Paragraphs
    markdown_text = re.sub(r'\n{2,}', r'</p><p>', markdown_text)
    markdown_text = f'<p>{markdown_text}</p>'

    return markdown_text

def process_markdown_file(input_file, output_file, css_file=None):
    if not os.path.isfile(input_file):
        print(f"Error: Input file '{input_file}' does not exist.")
        return

    with open(input_file, 'r') as file:
        markdown_text = file.read()

    html_text = convert_markdown_to_html(markdown_text)

    if css_file and os.path.isfile(css_file):
        with open(css_file, 'r') as file:
            css_text = file.read()
    else:
        css_text = '''
            body { font-family: Arial, sans-serif; line-height: 1.6; }
            h1, h2, h3, h4, h5, h6 { margin-top: 20px; margin-bottom: 10px; }
            ul, ol { margin-left: 20px; }
            pre { background-color: #f4f4f4; padding: 10px; }
            code { font-family: Consolas, monospace; }
            blockquote { border-left: 5px solid #ccc; padding-left: 10px; }
        '''

    with open(output_file, 'w') as file:
        file.write(f'''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{os.path.splitext(os.path.basename(input_file))[0]}</title>
    <style>{css_text}</style>
</head>
<body>
    <article>
        {html_text}
    </article>
</body>
</html>
        ''')

    print(f"Conversion complete. HTML file saved as '{output_file}'.")

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Convert Markdown to HTML')
    parser.add_argument('input_file', help='Input Markdown file')
    parser.add_argument('output_file', help='Output HTML file')
    parser.add_argument('-css', '--css-file', help='Custom CSS file (optional)')
    args = parser.parse_args()

    process_markdown_file(args.input_file, args.output_file, args.css_file)