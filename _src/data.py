"""Site settings and content data. Edit here, then run:  python3 build.py"""

SITE_URL = "https://toplehighvalleyhomes.com"
SITE_NAME = "Top Lehigh Valley Homes"

AGENT = {
    "name": "Shahla Davies",
    "title": "MBA, REALTOR®",
    "brokerage": "eXp Realty, LLC",
    "team": "The Eric T. Neith Team",
    "cell": "484-547-8259",
    "office": "888-397-7352",
    "email": "sdavies.realestate@gmail.com",
    "street": "1306 Hamilton St, 2nd Floor",
    "city": "Allentown",
    "state": "PA",
    "zip": "18102",
    "exp_site": "https://shahladavies.exprealty.com/",
    "google_profile": "https://share.google/T0n7nGEnEhdpYwefN",
    "google_review": "https://g.page/r/CYZmOkEJjnH7EBM/review",
    "zillow": "https://www.zillow.com/profile/ShahlaDavies",
}

# From Shahla's Zillow profile (Dec 2026)
RATING = {"score": "5.0", "count": 4, "sales": 81, "last12": 10, "range": "$225K to $1.2M", "avg": 487, "years_re": 12}

# Google Analytics 4 measurement ID, e.g. "G-ABC123XYZ". Leave "" until you have one.
GA4_ID = ""
# Google Search Console HTML-tag verification code (the content="..." value). Leave "" until you have one.
SEARCH_CONSOLE = ""

# Results bar. Set a number to show it; leave None to hide that stat until you have it.
STATS = [
    {"label": "Homes Sold", "value": 81, "prefix": "", "suffix": ""},
    {"label": "Average Sale Price", "value": 487, "prefix": "$", "suffix": "K"},
    {"label": "Star Rating on Zillow", "value": 5.0, "prefix": "", "suffix": "★", "decimals": 1},
    {"label": "Years in Real Estate", "value": 12, "prefix": "", "suffix": ""},
    {"label": "Years in Finance & Tech", "value": 22, "prefix": "", "suffix": ""},
]

# Featured Google reviews. Copy real reviews from Google only.
# Example: {"text": "...", "name": "Jane D.", "where": "Sold in Nazareth"}
REVIEWS = [
    {"text": "Shahla is knowledgeable, friendly and easy to work with.", "name": "Cynthia M.", "where": "Bought a townhome in the West Park Historic District, Allentown", "date": "Nov 2026"},
    {"text": "", "name": "Patrick J.", "where": "Bought a condo in Bethlehem", "date": "Aug 2026"},
    {"text": "…very easy to work with and would certainly call upon her services in the future.", "name": "Dean A.", "where": "Rented a home", "date": "Aug 2026"},
    {"text": "", "name": "Ratna R.", "where": "Bought a single-family home in Nazareth", "date": "Jul 2026"},
]

# YouTube video IDs (the part after v= in the link). Empty id shows a "coming soon" card.
VIDEOS = [
    {"id": "", "title": "Lehigh Valley Market Update", "text": "Monthly numbers, explained in plain English."},
    {"id": "", "title": "Home Tour", "text": "Walk through a featured Lehigh Valley listing."},
    {"id": "", "title": "Living in Nazareth", "text": "What it's really like to call Nazareth home."},
]

# Lehigh Valley market snapshot (Greater Lehigh Valley REALTORS®)
MARKET = {
    "month": "July 2026",
    "median": "$389,500",
    "median_note": "up 3.9% from $375,000 a year earlier",
    "dom": "17",
    "list_pct": "101.4%",
    "new_listings": "832",
    "source": "Greater Lehigh Valley REALTORS®, July 2026 market report",
}

# Properties. status: "active", "under-contract" or "sold".
LISTINGS = [
    {"status": "sold", "price": "Sold · $471,000", "street": "2623 Willow Street", "details": "3 bd · 2 ba · 3,276 sq ft", "city": "Coplay, PA 18037", "side": "Represented the seller",
     "img": "sold-willow-street-coplay-pa.webp", "alt": "Brick ranch home with two-car garage at 2623 Willow Street in Coplay, PA"},
    {"status": "sold", "price": "Sold · $465,000", "street": "5728 Pheasant Road", "details": "3 bd · 2 ba · 1,898 sq ft", "city": "Bethlehem, PA 18017", "side": "Represented the buyer",
     "img": "sold-5728-pheasant-road.webp", "pos": "50% 92%", "alt": "Ranch home on Pheasant Road in Bethlehem, PA"},
    {"status": "sold", "price": "Sold · $300,000", "street": "1806 West Chew Street", "details": "4 bd · 3 ba · 2,850 sq ft", "city": "Allentown, PA 18104", "side": "Represented the buyer",
     "img": "sold-1806-west-chew-street.webp", "alt": "Brick twin home with front porch on West Chew Street in Allentown, PA"},
    {"status": "sold", "price": "Sold · $374,900", "street": "5229 Garden View Lane", "details": "2 bd · 2 ba · 1,655 sq ft", "city": "Macungie, PA 18062", "side": "Represented the buyer",
     "img": "sold-5229-garden-view-lane-macungie-pa.webp", "alt": "Twin home with two-car garage on Garden View Lane in Macungie, PA"},
    {"status": "sold", "price": "Sold · $339,900", "street": "435 Levee Run", "details": "3 bd · 3 ba · 1,330 sq ft", "city": "Northampton, PA 18067", "side": "Represented the buyer",
     "img": "sold-435-levee-run-northampton-pa.webp", "alt": "Townhome on Levee Run in Northampton, PA"},
]

SPECIALTIES = [
    {"slug": "probate-estate", "title": "Probate & Estate Sales", "icon": "key",
     "short": "Calm, organized help for executors and families selling an inherited home.",
     "body": [
        "Selling a loved one's home is rarely just a real estate transaction. I work alongside executors, families and estate attorneys to keep the process organized and respectful, from the first walk-through to the closing table.",
        "I can help coordinate clean-outs, repairs, appraisals and access for out-of-town heirs, and I keep every decision-maker informed so nothing stalls.",
     ],
     "points": ["Coordinate with your estate attorney and executor", "Clean-out, donation and repair referrals",
                "Pricing for as-is or light-prep sales", "Updates for family members who live out of town"]},
    {"slug": "downsizing", "title": "Downsizing & 55+ Moves", "icon": "home",
     "short": "Right-size with a plan for timing, belongings and your next home.",
     "body": [
        "Moving out of a long-time family home is a big step. I help you plan the timing of the sale and the purchase so you're never rushed, and I connect you with trusted movers, organizers and estate-sale help.",
        "Whether you're looking at a 55+ community, a one-floor ranch or a low-maintenance townhome, we'll find the right fit close to the people and places you love.",
     ],
     "points": ["Sell-then-buy or buy-then-sell timing plans", "Senior move managers and estate-sale partners",
                "55+ communities across the Lehigh Valley", "One-level living and low-maintenance options"]},
    {"slug": "divorce", "title": "Divorce Real Estate", "icon": "balance",
     "short": "Neutral, transparent guidance when a home needs to be sold or valued.",
     "body": [
        "When a marriage ends, the house is often the biggest shared asset. I stay neutral, communicate clearly with both parties and their attorneys, and focus on a fair, well-documented process.",
        "I can provide market valuations, manage a sale with equal communication, or help one spouse plan a purchase of their next home.",
     ],
     "points": ["Neutral, equal communication with both parties", "Market valuations to support your attorneys",
                "Clear documentation at every step", "Help finding a fresh-start home"]},
    {"slug": "va-military", "title": "VA & Military Buyers", "icon": "star",
     "short": "Guidance for veterans and service members using VA home loan benefits.",
     "body": [
        "Veterans and service members have earned real advantages when buying a home. I'll connect you with lenders who know VA loans well and write offers that make sellers comfortable with VA financing.",
        "If you're relocating to the Lehigh Valley, I'll help you understand neighborhoods, commutes and school districts before you arrive.",
     ],
     "points": ["Referrals to experienced VA lenders", "Offers that present VA financing with confidence",
                "VA appraisal and inspection guidance", "Relocation help for incoming families"]},
    {"slug": "land-lots", "title": "Building Lots & Land", "icon": "map",
     "short": "Buying or selling land, from building lots to acreage.",
     "body": [
        "Land is different from a finished home. Zoning, utilities, perc tests, road access and township rules all affect value. I help buyers check what a parcel can really be used for and help sellers present land so its potential is clear.",
        "From a single building lot in Upper Nazareth to acreage in the Slate Belt or the Poconos, I'll help you understand the questions to ask.",
     ],
     "points": ["Zoning, sewer/septic and utility questions", "Township and subdivision considerations",
                "Pricing land with the right comparables", "Builder and surveyor referrals"]},
    {"slug": "luxury", "title": "Luxury Homes", "icon": "gem",
     "short": "Discreet, polished marketing and negotiation for distinctive Lehigh Valley properties.",
     "body": [
        "Higher-end homes call for a different approach: careful pricing with few true comparables, standout photography and video, and showings that respect your privacy. With sales up to $1.2 million, I bring the same data-driven strategy to every price point.",
        "For buyers, I help you look past the finishes to what matters for long-term value: land, location, condition, and the cost of ownership.",
     ],
     "points": ["Pricing when there are few true comparables", "Professional photography, video and targeted marketing",
                "Private, pre-qualified showings", "Skilled negotiation on price, terms and timing"]},
    {"slug": "first-time-buyers", "title": "First-Time Buyers", "icon": "door",
     "short": "Step-by-step help from pre-approval to keys in hand.",
     "body": [
        "Buying your first home should feel exciting, not overwhelming. I'll explain each step in plain English, introduce you to trusted lenders, and help you compare homes on what matters most to you.",
        "With a finance background, I'm happy to walk you through the numbers so you buy with confidence.",
     ],
     "points": ["Plain-English walkthrough of the process", "Lender introductions and assistance-program questions",
                "Smart offer strategy in a competitive market", "Inspection and negotiation support"]},
    {"slug": "relocation", "title": "Relocation to the Lehigh Valley", "icon": "compass",
     "short": "Moving here from New York, New Jersey or beyond? Start with a local.",
     "body": [
        "As a Lehigh Valley native, I can help you compare Nazareth, Bethlehem, Easton, Allentown and the surrounding townships on commute, schools, taxes and lifestyle.",
        "Virtual tours, video walk-throughs and clear communication make it easy to buy from a distance.",
     ],
     "points": ["Neighborhood and school-district orientation", "Video tours when you can't be here",
                "Commute planning for I-78, Route 22 and Route 33", "Trusted local vendor list"]},
]

COMMUNITIES = [
    {"slug": "nazareth", "photo": {"url": "https://upload.wikimedia.org/wikipedia/commons/thumb/b/be/Gray_Cottage%2C_Nazareth_PA_01.JPG/1280px-Gray_Cottage%2C_Nazareth_PA_01.JPG", "alt": "The 1740 Gray Cottage in Nazareth, PA", "author": "Shuvaev", "license": "CC BY-SA 3.0", "link": "https://commons.wikimedia.org/wiki/File:Gray_Cottage,_Nazareth_PA_01.JPG"}, "name": "Nazareth", "county": "Northampton County",
     "tag": "Home base · Upper Nazareth Township",
     "intro": "Nazareth is where I live and work. It pairs a classic small-town center with easy access to Route 33 and the rest of the Lehigh Valley.",
     "sections": [
        ("Small-town character", "Founded by Moravian settlers in the 1740s, the Borough of Nazareth still centers on its traditional town square, local shops and community events. It's also the long-time home of C.F. Martin & Co., the guitar maker whose factory and museum draw visitors from around the world."),
        ("Neighborhoods and homes", "Buyers here find everything from historic borough homes to newer single-family neighborhoods and townhomes in Upper Nazareth, Lower Nazareth and Bushkill townships. Many homes offer more yard and space than you'll find closer to the cities."),
        ("Getting around", "Route 33 connects Nazareth to Route 22 and I-78 to the south and the Poconos to the north, so many residents commute to Bethlehem, Easton, Allentown or New Jersey."),
        ("Outdoors", "Nearby Jacobsburg Environmental Education Center offers trails, fishing and nature programs, and the surrounding farmland gives the area an open, green feel."),
     ],
     "facts": [("Northampton County", "County"), ("Route 33", "Main corridor"), ("Nazareth Area SD", "School district")]},
    {"slug": "easton", "name": "Easton", "county": "Northampton County",
     "tag": "Where the Lehigh meets the Delaware",
     "intro": "Easton sits at the Forks of the Delaware, right across the river from New Jersey, with a walkable downtown and a strong arts and food scene.",
     "sections": [
        ("History and downtown", "Easton's Centre Square is one of the few places where the Declaration of Independence was publicly read in July 1776. Today the square hosts the Easton Farmers' Market, which has operated since 1752, along with restaurants, the State Theatre and the Crayola Experience."),
        ("Neighborhoods and homes", "Options range from historic row homes and Victorians in the city's College Hill and South Side neighborhoods to newer homes in Palmer, Forks and Williams townships."),
        ("Getting around", "Route 22 and I-78 make Easton a favorite for buyers who work in New Jersey or commute toward New York."),
        ("Education and culture", "Lafayette College on College Hill adds lectures, sports and arts events to the city's calendar."),
     ],
     "facts": [("Northampton County", "County"), ("Route 22 & I-78", "Commuter access"), ("Lafayette College", "Campus")]},
    {"slug": "allentown", "photo": {"url": "https://upload.wikimedia.org/wikipedia/commons/thumb/c/c2/Allentown.jpg/1280px-Allentown.jpg", "alt": "The city of Allentown, PA seen from the east side", "author": "Paul Leiby", "license": "see license on Wikimedia Commons", "link": "https://commons.wikimedia.org/wiki/File:Allentown.jpg"}, "name": "Allentown", "county": "Lehigh County",
     "tag": "The Lehigh Valley's largest city",
     "intro": "Allentown is the Lehigh Valley's largest city and one of Pennsylvania's biggest, with a revitalized downtown, parks and a wide range of home prices.",
     "sections": [
        ("City life", "Downtown's PPL Center hosts Lehigh Valley Phantoms hockey and concerts, and the surrounding blocks are full of restaurants and apartments. Coca-Cola Park is home to the Lehigh Valley IronPigs."),
        ("History", "During the Revolutionary War, the Liberty Bell was hidden in Allentown's Zion Church to keep it from British troops. The Liberty Bell Museum tells the story today."),
        ("Neighborhoods and homes", "Buyers can choose from city twins and row homes, the tree-lined West End, and suburban neighborhoods in South Whitehall, Salisbury and Whitehall townships."),
        ("Parks", "The city's park system, including Trexler Park and Cedar Creek Parkway, gives Allentown a surprising amount of green space."),
     ],
     "facts": [("Lehigh County", "County"), ("I-78 & Route 22", "Highway access"), ("LVIA nearby", "Airport")]},
    {"slug": "bethlehem", "photo": {"url": "https://upload.wikimedia.org/wikipedia/commons/thumb/9/91/Bethlehem_Pennsylvania_Main_Street.jpg/1280px-Bethlehem_Pennsylvania_Main_Street.jpg", "alt": "Main Street in downtown Bethlehem, PA", "author": "Tim Kiser", "license": "CC BY-SA 2.5", "link": "https://commons.wikimedia.org/wiki/File:Bethlehem_Pennsylvania_Main_Street.jpg"}, "name": "Bethlehem", "county": "Lehigh & Northampton Counties",
     "tag": "Christmas City, USA",
     "intro": "Bethlehem blends deep history with an active arts and music scene, from its Moravian historic district to the former Bethlehem Steel site.",
     "sections": [
        ("History", "Moravian settlers founded Bethlehem in 1741. Historic Moravian Bethlehem is part of a UNESCO World Heritage Site, and the city's holiday traditions earned it the name Christmas City, USA."),
        ("Arts and events", "SteelStacks, built on the former Bethlehem Steel plant, hosts concerts and festivals year-round and is one of the main stages for Musikfest, one of the country's largest free music festivals. Christkindlmarkt draws visitors every holiday season."),
        ("Neighborhoods and homes", "Choose from historic homes on the North and South Sides to suburban neighborhoods in Bethlehem Township, Hanover Township and Lower Saucon."),
        ("Education", "Lehigh University and Moravian University bring students, culture and sports to town."),
     ],
     "facts": [("Two counties", "Lehigh & Northampton"), ("Route 22 & I-78", "Highway access"), ("Lehigh & Moravian", "Universities")]},
]

ALSO_SERVE = "the Poconos, Berks County and Bucks County"

FAQ = [
    ("Which areas do you serve?",
     "I'm based in Nazareth (Upper Nazareth Township) and serve the whole Lehigh Valley, including Easton, Allentown and Bethlehem. I also help buyers and sellers in the Poconos, Berks County and Bucks County."),
    ("How is the Lehigh Valley real estate market right now?",
     "According to Greater Lehigh Valley REALTORS®, the median sale price in July 2026 was $389,500, up 3.9% from a year earlier. Homes sold in a median of 17 days at about 101% of list price. Every neighborhood is different, so I'm happy to pull numbers for your street."),
    ("How do you decide what my home is worth?",
     "I prepare a comparative market analysis using recent sales, active and pending listings near you, and your home's condition and updates. You can request one with the home value form on this site."),
    ("Can you help sell a house that's in an estate or probate?",
     "Yes. I regularly work with executors, families and estate attorneys, and I can help coordinate clean-outs, repairs and access for heirs who live out of town."),
    ("We're downsizing after many years in our home. Where do we start?",
     "Start with a conversation about timing. We'll plan whether to sell first or buy first, and I'll connect you with movers, organizers and estate-sale help so the move feels manageable."),
    ("Do you work with VA buyers?",
     "Yes. I'll introduce you to lenders experienced with VA loans and help you write offers that present VA financing with confidence."),
    ("How do I get started?",
     "Call or text 484-547-8259 (cell) or 888-397-7352 (office), or send a message through the contact form. I'll get back to you quickly."),
]
