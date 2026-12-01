"""Generate README.md for the Rockin4Life33 profile.

Edit the TECH / SOCIALS lists below, then run from the repo root:

    python3 scripts/gen_readme.py

Brands that Simple Icons (and therefore shields.io) dropped are embedded as data: URI
logos from scripts/icons/ (taken from simple-icons@9.21.0). Keep each badge URL under
~4 KB or GitHub's image proxy returns 414 and the badge breaks.
"""
import base64
import re
import sys
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ICON_DIR = ROOT / "scripts" / "icons"
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "README.md"

STYLE = "plastic"


def esc_label(text):
    # shields.io static badge path escaping: '-' -> '--', '_' -> '__', ' ' -> '%20'
    return urllib.parse.quote(text.replace("-", "--").replace("_", "__"), safe="")


def legacy_logo(slug, fill):
    """Return a data: URI for a brand Simple Icons removed (from v9.21.0), filled with `fill`."""
    svg = (ICON_DIR / f"{slug}.svg").read_text()
    svg = re.sub(r"<title>.*?</title>", "", svg)
    # Round coordinates to 1 decimal so the URL stays short enough for GitHub's image proxy.
    svg = re.sub(r"-?\d*\.\d+", lambda m: f"{float(m.group()):.1f}".rstrip("0").rstrip("."), svg)
    fill = f"#{fill}" if re.fullmatch(r"[0-9A-Fa-f]{6}", fill) else fill
    svg = svg.replace("<svg ", f'<svg fill="{fill}" ', 1)
    return "data:image/svg+xml;base64," + base64.b64encode(svg.encode()).decode()


def badge(ref, label, color, logo=None, logo_color="white", legacy=None, style=STYLE):
    params = [("style", style)]
    if legacy:
        params.append(("logo", legacy_logo(legacy, logo_color)))
    elif logo:
        params.append(("logo", logo))
        params.append(("logoColor", logo_color))
    query = urllib.parse.urlencode(params, quote_via=urllib.parse.quote, safe="")
    url = f"https://img.shields.io/badge/{esc_label(label)}-{color}?{query}"
    return ref, label, url


# (ref, label, bg color, simple-icons slug | None, logoColor, legacy slug | None)
TECH = {
    "Languages": [
        badge("csharp", "C#", "512BD4", legacy="csharp"),
        badge("vb", "Visual Basic", "512BD4", legacy="visualbasic"),
        badge("typescript", "TypeScript", "3178C6", "typescript"),
        badge("javascript", "JavaScript", "323330", "javascript", "F7DF1E"),
        badge("php", "PHP", "777BB4", "php"),
        badge("html5", "HTML5", "E34F26", "html5"),
        badge("css", "CSS", "663399", "css"),
        badge("bash", "Bash", "121011", "gnubash"),
        badge("powershell", "PowerShell", "5391FE", legacy="powershell"),
    ],
    "Frameworks & Runtimes": [
        badge("dotnet", ".NET", "512BD4", "dotnet"),
        badge("nodejs", "Node.js", "5FA04E", "nodedotjs"),
        badge("react", "React", "20232A", "react", "61DAFB"),
        badge("vue", "Vue", "35495E", "vuedotjs", "4FC08D"),
        badge("angular", "Angular", "DD0031", "angular"),
        badge("express", "Express", "404D59", "express", "61DAFB"),
        badge("hono", "Hono", "E36002", "hono"),
        badge("laravel", "Laravel", "FF2D20", "laravel"),
        badge("nextjs", "Next.js", "000000", "nextdotjs"),
        badge("vite", "Vite", "646CFF", "vite"),
        badge("tailwind", "Tailwind CSS", "06B6D4", "tailwindcss"),
    ],
    "APIs & Logging": [
        badge("swagger", "Swagger", "85EA2D", "swagger", "000000"),
        badge("scalar", "Scalar", "1A1A1A", "scalar"),
        badge("pino", "Pino", "687634", "pino"),
    ],
    "Cloud & DevOps": [
        badge("azure", "Azure", "0078D4", legacy="microsoftazure"),
        badge("azuredevops", "Azure DevOps", "0078D7", legacy="azuredevops"),
        badge("aws", "AWS", "232F3E", legacy="amazonaws", logo_color="FF9900"),
        badge("githubactions", "GitHub Actions", "2088FF", "githubactions"),
        badge("docker", "Docker", "2496ED", "docker"),
        badge("git", "Git", "F05032", "git"),
        badge("netlify", "Netlify", "000000", "netlify", "00C7B7"),
    ],
    "Data": [
        badge("sqlserver", "SQL Server", "CC2927", legacy="database"),  # brand logo is too large for a URL
        badge("postgres", "PostgreSQL", "4169E1", "postgresql"),
        badge("mysql", "MySQL", "4479A1", "mysql"),
        badge("sqlite", "SQLite", "003B57", "sqlite"),
        badge("mongodb", "MongoDB", "47A248", "mongodb"),
    ],
    "Testing & Quality": [
        badge("eslint", "ESLint", "4B32C3", "eslint"),
        badge("playwright", "Playwright", "2EAD33", legacy="playwright"),
    ],
    "Tools & AI": [
        badge("vscode", "VS Code", "007ACC", legacy="visualstudiocode"),
        badge("visualstudio", "Visual Studio", "5C2D91", legacy="visualstudio"),
        badge("rider", "Rider", "000000", "rider"),
        badge("datagrip", "DataGrip", "000000", "datagrip"),
        badge("postman", "Postman", "FF6C37", "postman"),
        badge("drawio", "draw.io", "F08705", "diagramsdotnet"),
        badge("npm", "npm", "CB3837", "npm"),
        badge("jira", "Jira", "0052CC", "jira"),
        badge("confluence", "Confluence", "172B4D", "confluence"),
        badge("claude", "Claude", "D97757", "claude"),
        badge("copilot", "GitHub Copilot", "000000", "githubcopilot"),
    ],
    "Tinkering": [
        badge("arduino", "Arduino", "00878F", "arduino"),
        badge("raspberrypi", "Raspberry Pi", "A22846", "raspberrypi"),
    ],
}

# (ref, label, color, logo, logoColor, legacy, link)
SOCIALS = [
    (*badge("s-site", "writchie.dev", "000000", "googlechrome"), "https://writchie.dev"),
    (*badge("s-linkedin", "LinkedIn", "0A66C2", legacy="linkedin"), "https://linkedin.com/in/wayne-ritchie"),
    (*badge("s-stackoverflow", "Stack Overflow", "F58025", "stackoverflow"), "https://stackoverflow.com/users/rockin4life33"),
    (*badge("s-discord", "Discord", "5865F2", "discord"), "https://discord.gg/Rockin4Life33"),
    (*badge("s-medium", "Medium", "000000", "medium"), "https://medium.com/@Rockin4Life33"),
    (*badge("s-quora", "Quora", "B92B27", "quora"), "https://quora.com/profile/Rockin4Life33"),
    (*badge("s-reddit", "Reddit", "FF4500", "reddit"), "https://reddit.com/user/Rockin4Life33"),
    (*badge("s-twitch", "Twitch", "9146FF", "twitch"), "https://twitch.tv/Rockin4Life33"),
    (*badge("s-youtube", "YouTube", "FF0000", "youtube"), "https://youtube.com/channel/UC3l3ETZgghOKUCHe6ULwj7w"),
]

PAYPAL = badge("paypal", "PayPal", "003087", "paypal", style="for-the-badge")

lines = []
w = lines.append

w("# Hi, I'm Wayne 👋")
w("")
w("> Father, outdoorsman, rock 'n roll & foosball junkie with a passion for mobile and web development.")
w("> Life-long learner. **Forever in beta…**")
w("")
w("- 🔭 Building APIs and web apps with .NET, TypeScript, Node (Express & Hono), and React")
w("- 🌱 Leveling up on AI-assisted development with Claude and GitHub Copilot")
w("- 💬 Ask me about C# / .NET, Node APIs, Azure, and SQL")
w("- 🌐 [writchie.dev](https://writchie.dev)")
w("")
w("## 🌐 &nbsp;Connect")
w("")
w(" ".join(f"[![{label}][{ref}]]({link})" for ref, label, _url, link in SOCIALS))
w("")
w("## 💻 &nbsp;Tech")
w("")
for group, items in TECH.items():
    w(f"**{group}**  ")
    w(" ".join(f"![{label}][{ref}]" for ref, label, _url in items))
    w("")
w("## 📊 &nbsp;GitHub Stats")
w("")
w("![GitHub metrics](./metrics.svg)")
w("")
w("![GitHub streak](https://streak-stats.demolab.com/?user=Rockin4Life33&theme=chartreuse-dark&hide_border=false)")
w("")
w("## 🏆 &nbsp;GitHub Trophies")
w("")
# Third-party host (public data only). lowlighter/metrics' achievements plugin is broken upstream
# (lowlighter/metrics#1706) - switch back to it once a fix is released.
w("![GitHub trophies](https://github-trophies.vercel.app/?username=Rockin4Life33&theme=onestar&no-frame=false&no-bg=false&margin-w=12&margin-h=12)")
w("")
w("---")
w("")
w("## 💰 &nbsp;Buy me a cup of coffee")
w("")
w(f"[![{PAYPAL[1]}][{PAYPAL[0]}]](https://paypal.me/Rockin4Life33)")
w("")
w("![Profile views](https://komarev.com/ghpvc/?username=Rockin4Life33&label=Profile%20views&color=0e75b6&style=flat)")
w("")
w("<!-- Badge definitions (generated; edit labels/colors here) -->")
for ref, _label, url, _link in SOCIALS:
    w(f"[{ref}]: {url}")
for items in TECH.values():
    for ref, _label, url in items:
        w(f"[{ref}]: {url}")
w(f"[{PAYPAL[0]}]: {PAYPAL[2]}")

OUT.write_text("\n".join(lines) + "\n")

longest = max((len(u), r) for items in TECH.values() for r, _l, u in items)
print(f"wrote {OUT} ({OUT.stat().st_size} bytes); longest badge URL {longest}")
