def generate_pages(keywords):
    pages = []

    for kw in keywords:
        page = {
            "title": f"Prix {kw['service']} {kw['profile']} à {kw['city']}",
            "service": kw["service"],
            "profile": kw["profile"],
            "city": kw["city"],
            "slug": f"{kw['service']}-{kw['profile']}-{kw['city']}"
                    .lower()
                    .replace(" ", "-")
        }
        pages.append(page)

    print(f"📄 {len(pages)} pages générées")
    return pages

