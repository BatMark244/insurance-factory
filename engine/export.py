import os
from jinja2 import Template

def export_site(site):
    os.makedirs("output", exist_ok=True)

    with open("templates/price_page.html", "r") as f:
        template = Template(f.read())

    for page in site["pages"]:
        html = template.render(
            title=page["title"],
            service=page["service"],
            profile=page["profile"],
            city=page["city"]
        )

        filename = f"output/{page['slug']}.html"
        with open(filename, "w") as f:
            f.write(html)

    print(f"📤 {len(site['pages'])} fichiers HTML générés dans /output")

