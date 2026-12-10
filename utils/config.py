from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "database" / "cars.db"
RAW_DIR = ROOT / "data" / "raw_webscraper"

# Evaluation forms: paste the public links here once the forms are deployed.
KOBO_URL = "https://ee.kobotoolbox.org/x/axZak6vc"
GOOGLE_FORM_URL = "https://docs.google.com/forms/d/e/1FAIpQLSegwXOVOeXaroPVfbOM-jwTurkq-tu3edvlWhrGejM4B8fkrA/viewform"

SOURCES = {
    "dakar_auto": {
        "label": "Dakar-Auto",
        "site": "dakar-auto.com",
        "url": "https://dakar-auto.com/senegal/voitures-4?&page={page}",
        "max_pages": 2780,
        "clean_table": "dakar_auto",
        "scraped_table": "dakar_auto_scraped",
        "raw_file": "dakar_auto_webscraper.csv",
        "variables": "brand, model, year, condition, price, mileage, transmission, fuel, owner, image, category",
    },
    "gaaraas": {
        "label": "Gaaraas",
        "site": "gaaraas.com",
        "url": "https://www.gaaraas.com/fr/users/dakar-auto?page={page}",
        "max_pages": 100,
        "clean_table": "gaaraas",
        "scraped_table": "gaaraas_scraped",
        "raw_file": "gaaraas_webscraper.csv",
        "variables": "brand, model, year, price, mileage, gearbox, region",
    },
}
