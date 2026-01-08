from engine.keywords import generate_keywords
from engine.pages import generate_pages
from engine.site import build_site
from engine.export import export_site

def main():
    print("🚀 Insurance Factory – démarrage")

    keywords = generate_keywords()
    pages = generate_pages(keywords)
    site = build_site(pages)
    export_site(site)

    print("✅ Site généré avec succès")

if __name__ == "__main__":
    main()

