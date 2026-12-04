# Stories for Friday 4 December 2026, verified from reports dated that day.
# Each story: (region, headline, detail, verification label).
# Feature cards are 1-12; the index is 13-40. Every story happened on, or was
# first reported on, Friday 4 December 2026 in some time zone. Nothing here
# is from an earlier day. Sources include Reuters, AFP, BBC, Euronews,
# KCNA, the Reserve Bank of India, the ACCC and the WMO roundups of the day.

FEATURE = [
    ("UKRAINE - WAR",
     "Kyiv mourns 13 killed",
     "Strikes on 2-3 Dec killed 13; four died at a mall.",
     "CONFIRMED"),
    ("INDIA - ECONOMY",
     "India hikes rates by half a point",
     "Repo rate up to 6% as inflation tops 6% ceiling.",
     "OFFICIAL"),
    ("MIDDLE EAST - HORMUZ",
     "Iran claims tanker hit a sea mine",
     "Tanker 'caught fire on a covert exit'; unverified.",
     "REPORTED"),
    ("ASIA - KOREA",
     "Kim Jong Un returns home",
     "Home by armoured train after state visit to China.",
     "CONFIRMED"),
    ("AMERICAS - VENEZUELA",
     "Gonzalez returns to Venezuela",
     "Exiled leader lands home after Maduro's removal.",
     "CONFIRMED"),
    ("EUROPE - LABOUR",
     "Italy stops for a general strike",
     "24-hour walkout halts rail, transport, schools.",
     "CONFIRMED"),
    ("USA - TECH",
     "Nvidia chief grilled in Senate",
     "Huang faces claims chips were smuggled to China.",
     "CONFIRMED"),
    ("EUROPE - SERBIA",
     "Serbia's ruling party boycotts vote",
     "Vucic party quits 27 Dec race; Student List leads.",
     "CONFIRMED"),
    ("ASIA - INDONESIA",
     "Prabowo defends his economy drive",
     "Touts Danantara in Bali as rupiah hits record lows.",
     "REPORTED"),
    ("OCEANIA - COURTS",
     "Woolworths misled shoppers",
     "Court: its discount tickets were not genuine.",
     "OFFICIAL"),
    ("OCEANIA - WEATHER",
     "Sydney swelters in first heatwave",
     "Fire bans as west Sydney hits 40C.",
     "CONFIRMED"),
    ("ASIA - PHILIPPINES",
     "Duterte takes the stand",
     "VP Sara testifies at her impeachment trial.",
     "CONFIRMED"),
]

# Index lines: short headlines only, one line each.
INDEX = [
    "Berlin summons Russian envoy",
    "EU cuts asylum relocation pool",
    "Lavrov: leaked call tape is real",
    "US jobs report due; 90,000 expected",
    "Trump signs energy permitting law",
    "EU widens checks on shadow fleet",
    "Oil falls $2; Brent $92.94",
    "Bitcoin steadies near $93,000",
    "Big Tech warns AI threatens encryption",
    "Sensex swings 400 points on hike",
    "Nikkei tops 62,000, then slips",
    "SoftBank jumps about 10% in Tokyo",
    "Anthropic fast-tracked to Nasdaq-100",
    "Saudis down Houthi missile again",
    "UN condemns Darfur aid-house strike",
    "Chess Game 9: Sindarov leads 5-3",
    "U-17 World Cup: Italy, Brazil win",
    "Newcastle stun Man Utd 2-1",
    "Chiefs beat Rams 17-10; Tucker debuts",
    "Juventus reach Coppa quarters 2-1",
    "MLS unveils radical format overhaul",
    "Mercosur summit opens in Montevideo",
    "Kampala farewells singer Chameleone",
    "Bolton due to be sentenced today",
    "Asian health ministers meet",
    "COSAFA U-17 opens in Maputo",
    "Estonia shuts border with Russia",
    "Rubio: Russia not serious on peace",
]

# World-map dots: (longitude, latitude) of places in the day's news.
PLACES = [
    (30.5, 50.5),    # Kyiv
    (77.2, 28.6),    # New Delhi
    (51.4, 35.7),    # Tehran
    (125.8, 39.0),   # Pyongyang
    (-66.9, 10.5),   # Caracas
    (12.5, 41.9),    # Rome
    (-77.0, 38.9),   # Washington
    (106.8, -6.2),   # Jakarta
    (151.2, -33.9),  # Sydney
    (121.0, 14.6),   # Manila
    (46.7, 24.7),    # Riyadh
    (6.1, 46.2),     # Geneva
    (20.5, 44.8),    # Belgrade
    (-56.2, -34.9),  # Montevideo
    (32.6, 0.3),     # Kampala
    (32.6, -25.9),   # Maputo
    (24.9, 12.1),    # Nyala, Darfur
    (-0.1, 51.5),    # London
    (2.4, 48.9),     # Paris
    (37.6, 55.8),    # Moscow
    (116.4, 39.9),   # Beijing
    (127.0, 37.5),   # Seoul
    (139.7, 35.7),   # Tokyo
]

# UTC timeline of the day: (hour as float, short label).
TIMELINE = [
    (1.5, "Chiefs 17-10 Rams"),
    (4.75, "RBI hikes to 6%"),
    (6.5, "Gonzalez lands home"),
    (7.0, "Iran mine claim"),
    (8.0, "Italy strike begins"),
    (13.5, "US jobs report due"),
    (14.0, "Chess Game 9, Geneva"),
    (23.0, "College title games"),
]

STORY_COUNT = len(FEATURE) + len(INDEX)  # 40
