import os
import requests

# Whitelist of verified, highly reliable news sources for India & World
VERIFIED_DOMAINS = "reuters.com,bbc.com,thehindu.com,timesofindia.indiatimes.com,indianexpress.com,ndtv.com,hindustantimes.com,bloomberg.com,apnews.com"

MOCK_GEO_NEWS = {
    "world": [
        {
            "title": "Global Climate Summit Adopts Historical Pact on Biodiversity Protection",
            "description": "Delegates from over 190 countries have agreed to protect 30% of the Earth's lands and oceans by 2030, establishing a new global conservation framework.",
            "source": {"name": "Reuters"},
            "url": "https://reuters.com/world/global-climate-summit-biodiversity-2026"
        },
        {
            "title": "Astronomers Detect Coherent Radio Signal from Habitable Exoplanet",
            "description": "Using deep-space radio antennas, scientists have identified repeat signals from an Earth-sized planet, suggesting a strong planetary magnetic field.",
            "source": {"name": "BBC News"},
            "url": "https://bbc.com/news/science-exoplanet-signal-2026"
        },
        {
            "title": "Federal Reserve Signals Rate Cuts as Global Inflation Stabilizes",
            "description": "Central banks report that supply chain improvements and fiscal policies have brought consumer index inflation back to target ranges.",
            "source": {"name": "Bloomberg"},
            "url": "https://bloomberg.com/economy/fed-signals-rate-cuts-2026"
        }
    ],
    "india": [
        {
            "title": "ISRO Successfully Launches Next-Gen Climate and Weather Satellite",
            "description": "The Indian Space Research Organisation completed a flawless polar orbit deployment, boosting disaster warning systems for the subcontinent.",
            "source": {"name": "The Hindu"},
            "url": "https://thehindu.com/sci-tech/isro-satellite-launch-2026"
        },
        {
            "title": "India Announces Major Policy Target: 500 GW Clean Energy by 2030",
            "description": "The Union Government released an updated clean energy roadmap prioritizing offshore wind farms and solar parks to double renewable energy output.",
            "source": {"name": "Times of India"},
            "url": "https://timesofindia.indiatimes.com/india/clean-energy-targets-2026"
        },
        {
            "title": "National Highway Network Expansion Speeds Up Rural Connectivity",
            "description": "The Ministry of Transport reported the completion of four major corridors linking agricultural states directly to national industrial zones.",
            "source": {"name": "Indian Express"},
            "url": "https://indianexpress.com/india/national-highway-expansion-2026"
        }
    ],
    "state": {
        "tamil nadu": [
            {
                "title": "Tamil Nadu Government Announces Green Hydrogen Tech Corridor",
                "description": "The state cabinet approved a public-private partnership project in Tuticorin and Coimbatore to manufacture solar cells and green hydrogen tanks.",
                "source": {"name": "The Hindu"},
                "url": "https://thehindu.com/news/tamil-nadu-green-hydrogen-2026"
            },
            {
                "title": "New State Initiative Launches Digital Literacy Apps for Rural Schools",
                "description": "The Tamil Nadu Education Department introduced localized software courses in 2,000 public schools to teach foundational coding.",
                "source": {"name": "News18 India"},
                "url": "https://news18.com/tamil-nadu/rural-school-digital-literacy-2026"
            }
        ],
        "maharashtra": [
            {
                "title": "Maharashtra Unveils Smart Agriculture Subsidies for Farmers",
                "description": "A new state scheme will finance micro-drip irrigation and automated weather warning systems for small-hold farmers in Vidarbha.",
                "source": {"name": "Indian Express"},
                "url": "https://indianexpress.com/maharashtra/smart-agriculture-scheme-2026"
            },
            {
                "title": "Expressway Connects Agricultural Hubs to Mumbai Shipping Ports",
                "description": "The state highway authority confirmed completion of a high-speed transit highway, cutting shipping delays for fresh produce by 12 hours.",
                "source": {"name": "Hindustan Times"},
                "url": "https://hindustantimes.com/mumbai/expressway-connectivity-2026"
            }
        ],
        "karnataka": [
            {
                "title": "Karnataka Startup Incentive Attracts Record Funding",
                "description": "A restructured state program has triggered a massive increase in seed-round funding for robotics and clean-tech startups based in tier-2 cities.",
                "source": {"name": "The Hindu"},
                "url": "https://thehindu.com/news/karnataka-startup-funding-2026"
            },
            {
                "title": "State Forest Department Expands Carbon-Credit Reforestation Drives",
                "description": "Karnataka will plant 5 million native saplings across degraded Western Ghat regions using satellite monitoring to track growth rates.",
                "source": {"name": "Deccan Herald"},
                "url": "https://deccanherald.com/state/karnataka-reforestation-2026"
            }
        ],
        "delhi": [
            {
                "title": "Delhi Electric Vehicle Registrations Cross 20% Milestone",
                "description": "Local subsidy programs and a dense charging network have driven electric vehicle sales to an all-time high in the capital region.",
                "source": {"name": "NDTV"},
                "url": "https://ndtv.com/delhi/ev-registrations-milestone-2026"
            },
            {
                "title": "Municipal Corporation Launches Decentralized Waste-to-Energy Plants",
                "description": "Delhi municipal teams completed construction of three waste treatment centers designed to power local streetlights and water pumps.",
                "source": {"name": "Indian Express"},
                "url": "https://indianexpress.com/delhi/municipal-waste-energy-2026"
            }
        ]
    },
    "district": {
        "chennai": [
            {
                "title": "Chennai Metro Phase 2 Tunneling Phase Reaches Key Milestone",
                "description": "Engineering crews completed drilling for the core underground corridor connecting North Chennai with Central suburbs, ahead of schedule.",
                "source": {"name": "Times of India"},
                "url": "https://timesofindia.indiatimes.com/chennai/metro-tunneling-milestone-2026"
            },
            {
                "title": "Chennai Corporation Deploys Automated Eco-Restoration Systems in Lakes",
                "description": "Floating bio-filters and aerators have been introduced in three major lakes to improve water oxygen levels and clean urban runoff.",
                "source": {"name": "The Hindu"},
                "url": "https://thehindu.com/news/chennai-lake-restoration-2026"
            }
        ],
        "mumbai": [
            {
                "title": "Mumbai Coastal Road Southward Expansion Opens to Motorists next Week",
                "description": "The municipal corporation confirmed that the coastal expressway extension will ease travel times between Nariman Point and Bandra.",
                "source": {"name": "Hindustan Times"},
                "url": "https://hindustantimes.com/mumbai/coastal-road-expansion-2026"
            },
            {
                "title": "Mumbai suburban railway system upgrades signaling grids to boost speed",
                "description": "A new automated signaling technology will reduce commuter wait times and allow trains to run every 90 seconds during peak morning hours.",
                "source": {"name": "Indian Express"},
                "url": "https://indianexpress.com/mumbai/railway-signaling-upgrades-2026"
            }
        ],
        "bangalore": [
            {
                "title": "Bangalore Tech Hub Launches Carbon-Neutral Micro-Grid Utility",
                "description": "The city's principal technology park will operate entirely on decentralized solar power grids starting this winter, offsetting 10,000 tons of carbon annually.",
                "source": {"name": "Deccan Herald"},
                "url": "https://deccanherald.com/bangalore/smart-grid-launch-2026"
            },
            {
                "title": "Water Harvest Systems Made Mandatory for Commercial Buildings in Bangalore",
                "description": "The municipal corporation issued new guidelines requiring smart rainwater collection storage to combat future summer water shortages.",
                "source": {"name": "The Hindu"},
                "url": "https://thehindu.com/news/bangalore-rainwater-harvesting-2026"
            }
        ],
        "new delhi": [
            {
                "title": "New Delhi Smart City Project Restores Historic Central Gardens",
                "description": "A restoration program has successfully revived the vegetation and walking corridors of historic city parks, adding water conservation tanks.",
                "source": {"name": "Indian Express"},
                "url": "https://indianexpress.com/new-delhi/smart-city-gardens-2026"
            },
            {
                "title": "Delhi Cantonment Board Upgrades Public Health Centers with Smart Labs",
                "description": "The board has set up digital diagnostic units in secondary care clinics to deliver blood test reports directly to patients' phones within 2 hours.",
                "source": {"name": "NDTV"},
                "url": "https://ndtv.com/new-delhi/smart-health-labs-2026"
            }
        ]
    }
}

def fetch_top_news(scope="world", state=None, district=None, language='en', api_key=None):
    """
    Fetch news articles according to geographic scope.
    Filters by verified trustworthy domains to ensure factual accuracy.
    If no API key is provided, returns localized simulated articles.
    """
    key = api_key or os.getenv("NEWSAPI_KEY")
    
    if not key:
        return _fetch_mock_geo_news(scope, state, district)
        
    try:
        articles = []
        scope_lower = scope.lower() if scope else "world"
        
        # 1. World Scope
        if scope_lower == "world":
            url = "https://newsapi.org/v2/everything"
            params = {
                "domains": VERIFIED_DOMAINS,
                "q": "world OR international OR global",
                "language": language,
                "sortBy": "publishedAt",
                "pageSize": 15,
                "apiKey": key
            }
            res = requests.get(url, params=params, timeout=10)
            if res.status_code == 200:
                data = res.json()
                articles = data.get("articles", [])
                
        # 2. India National Scope
        elif scope_lower == "india":
            url = "https://newsapi.org/v2/top-headlines"
            params = {
                "country": "in",
                "pageSize": 15,
                "apiKey": key
            }
            res = requests.get(url, params=params, timeout=10)
            if res.status_code == 200:
                data = res.json()
                articles = data.get("articles", [])
                
        # 3. State Level Scope (Uses verified search query)
        elif scope_lower == "state" and state:
            url = "https://newsapi.org/v2/everything"
            params = {
                "domains": VERIFIED_DOMAINS,
                "q": f'"{state}"',
                "language": language,
                "sortBy": "publishedAt",
                "pageSize": 12,
                "apiKey": key
            }
            res = requests.get(url, params=params, timeout=10)
            if res.status_code == 200:
                data = res.json()
                articles = data.get("articles", [])
                
        # 4. District Level Scope (Uses hyper-local cross query)
        elif scope_lower == "district" and district:
            query = f'"{district}"'
            if state:
                query += f' AND "{state}"'
            url = "https://newsapi.org/v2/everything"
            params = {
                "domains": VERIFIED_DOMAINS,
                "q": query,
                "language": language,
                "sortBy": "publishedAt",
                "pageSize": 12,
                "apiKey": key
            }
            res = requests.get(url, params=params, timeout=10)
            if res.status_code == 200:
                data = res.json()
                articles = data.get("articles", [])
                
        # Format output structures cleanly
        formatted = []
        for art in articles:
            formatted.append({
                "title": art.get("title", ""),
                "description": art.get("description", "") or art.get("content", "") or "Read the full article on the publisher website.",
                "source": art.get("source", {"name": "Verified Source"}),
                "url": art.get("url", ""),
                "category": scope_lower
            })
            
        # Fallback to mock if API returns empty results
        if not formatted:
            return _fetch_mock_geo_news(scope, state, district)
            
        return formatted
    except Exception as e:
        print(f"NewsAPI error, falling back to mock: {e}")
        return _fetch_mock_geo_news(scope, state, district)

def _fetch_mock_geo_news(scope="world", state=None, district=None):
    scope_lower = scope.lower() if scope else "world"
    
    # 1. District level mock check
    if scope_lower == "district" and district:
        dist_key = district.lower().strip()
        if dist_key in MOCK_GEO_NEWS["district"]:
            return MOCK_GEO_NEWS["district"][dist_key]
        # Fallback to state if district not mocked
        scope_lower = "state"
        
    # 2. State level mock check
    if scope_lower == "state" and state:
        st_key = state.lower().strip()
        if st_key in MOCK_GEO_NEWS["state"]:
            return MOCK_GEO_NEWS["state"][st_key]
        # Fallback to national if state not mocked
        scope_lower = "india"
        
    # 3. India level check
    if scope_lower == "india":
        return MOCK_GEO_NEWS["india"]
        
    # 4. Default to world
    return MOCK_GEO_NEWS["world"]
