#!/usr/bin/env python3
# Author : @ALIF101XL
# License : MIT Indonesia
# Focus : eLearning - Study

import sys
import os
import markdown

CSS = """
<style>
:root{
    --bg:#000000;
    --text:#1dff1a;
    --heading:#f80000;
    --border:#ff0e0e;
    --link:#ff0303;
    --quote-bg:#000000;
    --quote-border:#18f3ff;
    --table-header:#11eeff;
}
*{
    box-sizing:border-box;
}
body{
    max-width:1000px;
    margin:auto;
    padding:40px;
    font-family:Arial,Helvetica,sans-serif;
    line-height:1.8;
    background:var(--bg);
    color:var(--text);
}
h1,h2,h3,h4,h5,h6{
    color:var(--heading);
    margin-top:30px;
    margin-bottom:15px;
    border-bottom:1px solid var(--border);
    padding-bottom:8px;
}
p{
    margin:15px 0;
}
a{
    color:var(--link);
    text-decoration:none;
}
a:hover{
    text-decoration:underline;
}
img{
    max-width:100%;
    height:auto;
    border-radius:10px;
    box-shadow:0 2px 8px rgba(144,0,0,0.15);
}
blockquote{
    border-left:4px solid var(--quote-border);
    background:var(--quote-bg);
    padding:12px 20px;
    margin:15px 0;
    border-radius:6px;
}
table{
    width:100%;
    border-collapse:collapse;
    margin:20px 0;
}
th,td{
    border:1px solid #00f786;
    padding:12px;
    text-align:left;
}
th{
    background:var(--table-header);
    color:white;
}
tr:nth-child(even){
    background:#000;
}
hr{
    border:none;
    border-top:1px solid #07feff;
    margin:30px 0;
}
ul,ol{
    padding-left:25px;
}
li{
    margin:5px 0;
}
code{
    background:#000;
    padding:2px 6px;
    border-radius:4px;
    font-family:Consolas,Monaco,monospace;
}
.codehilite{
    background:#000;
    border-radius:10px;
    overflow-x:auto;
    margin:20px 0;
    padding:15px;
}
.codehilite pre{
    margin:0;
}
pre{
    overflow-x:auto;
}
.toc{
    background:#000;
    border:1px solid #22fff2;
    border-radius:8px;
    padding:15px;
    margin:20px 0;
}
.toc ul{
    list-style:none;
    padding-left:15px;
}
.toc a{
    text-decoration:none;
}
footer{
    margin-top:40px;
    padding-top:20px;
    border-top:1px solid #ff0303;
    color:#1cff16;
    font-size:14px;
}
@media(max-width:768px){
    body{
        padding:20px;
    }
    table{
        display:block;
        overflow-x:auto;
    }
}
</style>
"""

def markdown_to_html(md_file):
    try:
        with open(md_file, "r", encoding="utf-8") as f:
            md_content = f.read()
        html_content = markdown.markdown(
            md_content,
            extensions=[
                "tables",
                "fenced_code",
                "toc",
                "codehilite",
                "attr_list",
                "md_in_html"
            ]
        )

        title = os.path.basename(md_file)

        html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
{CSS}
</head>
<body>
{html_content}
<footer>
Generated from: {title}
</footer>
</body>
</html>"""

        output_file = os.path.splitext(md_file)[0] + ".html"

        with open(output_file, "w", encoding="utf-8") as f:
            f.write(html)

        print(f"[+] {md_file} -> {output_file}")
        return True

    except Exception as e:
        print(f"[-] Failed: {md_file}")
        print(f"{e}")
        return False

def main():
    if len(sys.argv) < 2:
        print("Markdown to HTML Converter")
        print("")
        print("Usage:")
        print(f" {sys.argv[0]} README.md")
        print(f" {sys.argv[0]} *.md")
        print(f" {sys.argv[0]} docs/*.md")
        print(f" {sys.argv[0]} README.md INSTALL.md")
        print("")
        sys.exit(1)

    files = sys.argv[1:]
    success = 0
    failed = 0

    for md_file in files:
        if not os.path.isfile(md_file):
            print(f"[!] Skip (not found): {md_file}")
            failed += 1
            continue

        if not md_file.lower().endswith(".md"):
            print(f"[!] Skip (not markdown): {md_file}")
            continue

        if markdown_to_html(md_file):
            success += 1
        else:
            failed += 1

    print("")
    print("========== SUMMARY ==========")
    print(f"Success : {success}")
    print(f"Failed : {failed}")
    print("=============================")

if __name__ == "__main__":
    main()