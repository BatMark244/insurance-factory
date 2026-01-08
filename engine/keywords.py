def generate_keywords():
    keywords = []

    services = ["assurance auto", "assurance habitation"]
    profiles = ["jeune conducteur", "senior"]
    cities = ["Paris", "Lyon", "Marseille"]

    for service in services:
        for profile in profiles:
            for city in cities:
                keywords.append({
                    "service": service,
                    "profile": profile,
                    "city": city
                })

    print(f"🔑 {len(keywords)} requêtes générées")
    return keywords

