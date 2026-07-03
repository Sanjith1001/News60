import os
import google.generativeai as genai

def summarize_news(articles, target_language="en", scope="world", state=None, district=None, api_key=None):
    """
    Summarize news articles using the Gemini API, contextualized to the geographic scope.
    If no API key is provided, returns a high-quality simulated summary.
    """
    key = api_key or os.getenv("GEMINI_API_KEY")
    
    if not key:
        return _summarize_mock_geo_news(articles, target_language, scope, state, district)
        
    try:
        genai.configure(api_key=key)
        model = genai.GenerativeModel("gemini-2.5-flash")
        
        articles_text = ""
        for i, art in enumerate(articles, 1):
            articles_text += f"Article {i}:\nTitle: {art.get('title')}\nDescription: {art.get('description')}\nSource: {art.get('source', {}).get('name')}\n\n"
            
        location_context = "global news"
        if scope == "india":
            location_context = "national Indian headlines"
        elif scope == "state" and state:
            location_context = f"regional news for the state of {state}"
        elif scope == "district" and district:
            location_context = f"hyper-local news for {district} district in {state}"
            
        prompt = f"""
You are a professional news editor. Your task is to read the news articles provided below and write a point-wise daily briefing covering the latest {location_context}.

Requirements:
1. Format: Provide exactly 3 or 4 bullet points, where each bullet point starts with a bullet character "• ". Output each bullet point on a new line.
2. Target length: Short and concise bullet points (designed to take approximately 60 seconds in total to read).
3. Do NOT include any greeting or introduction (like "Good morning", "Here is your daily briefing", etc.). Start directly with the first bullet point.
4. Do NOT include any sign-off or outro (like "That completes your news briefing", "Stay informed", etc.).
5. Tone: Engaging, factual, and direct.
6. Language: The briefing MUST be written in the language corresponding to code: '{target_language}'. (e.g., if 'en', write in English. If 'te', write in Telugu (తెలుగు). If 'es', write in Spanish. If 'fr', write in French. If 'de', write in German).
7. References: Do not cite article numbers or source URLs.

Articles to summarize:
{articles_text}

Point-wise Daily Briefing:
"""
        response = model.generate_content(prompt)
        summary = response.text.strip()
        
        if summary.startswith("```"):
            lines = summary.split("\n")
            if lines[0].startswith("```"):
                lines = lines[1:]
            if lines[-1].startswith("```"):
                lines = lines[:-1]
            summary = "\n".join(lines).strip()
            
        return summary
    except Exception as e:
        print(f"Gemini API error, falling back to mock summary: {e}")
        return _summarize_mock_geo_news(articles, target_language, scope, state, district)

def generate_deep_dive(article, target_language="en", api_key=None):
    """
    Generate exactly 3 key takeaways / bullet points summarizing the selected article.
    """
    key = api_key or os.getenv("GEMINI_API_KEY")
    
    if not key:
        return _mock_deep_dive(article, target_language)
        
    try:
        genai.configure(api_key=key)
        model = genai.GenerativeModel("gemini-2.5-flash")
        
        prompt = f"""
You are a factual, concise news analyst. Read the article details below and write exactly 3 high-impact, bullet-point key takeaways.

Requirements:
1. Output exactly 3 bullet points. No intro, no outro, no headers.
2. Be factual, objective, and clear.
3. Write the bullet points in the language corresponding to: '{target_language}'.
4. Each bullet point should be one concise sentence.

Article Details:
Title: {article.get('title')}
Description/Content: {article.get('description')}

Key Takeaways:
"""
        response = model.generate_content(prompt)
        bullets = response.text.strip().split("\n")
        
        cleaned_bullets = []
        for b in bullets:
            b_clean = b.strip()
            if b_clean.startswith("-") or b_clean.startswith("*") or b_clean.startswith("•") or (len(b_clean) > 2 and b_clean[0].isdigit() and b_clean[1] == '.'):
                b_clean = b_clean.lstrip("-*• ").strip()
                if len(b_clean) > 2 and b_clean[0].isdigit() and b_clean[1] == '.':
                     b_clean = b_clean[2:].strip()
            if b_clean:
                cleaned_bullets.append(b_clean)
                
        cleaned_bullets = cleaned_bullets[:3]
        while len(cleaned_bullets) < 3:
            cleaned_bullets.append("Read the full coverage for more details.")
            
        return cleaned_bullets
    except Exception as e:
        print(f"Gemini detail error, falling back to mock: {e}")
        return _mock_deep_dive(article, target_language)

def _summarize_mock_geo_news(articles, language="en", scope="world", state=None, district=None):
    lang = language.lower() if language else "en"
    
    if lang != "en":
        fallbacks = {
            "te": [
                "• ప్రాంతీయ పర్యవేక్షణ మరియు స్థానిక అభివృద్ధి ప్రాజెక్టులు ప్రస్తుతం పురోగతిలో ఉన్నాయి.",
                "• ధృవీకరించబడిన అధికారులు అన్ని నవీకరణలు మరియు పబ్లిక్ విడుదలలను ట్రాక్ చేస్తున్నారు.",
                "• అధికారిక మార్గదర్శకాలు మరియు వనరులను సమీక్షించవలసిందిగా ప్రజలను కోరడమైనది."
            ],
            "es": [
                "• Los proyectos de desarrollo local y monitoreo regional están en marcha.",
                "• Las autoridades verificadas están rastreando todas las actualizaciones.",
                "• Se alienta a las comunidades a revisar las pautas oficiales."
            ],
            "fr": [
                "• Des projets de développement locaux et de suivi régional sont en cours.",
                "• Les autorités vérifiées suivent de près toutes les mises à jour.",
                "• Les communautés sont invitées à consulter les directives officielles."
            ],
            "de": [
                "• Regionale Überwachungs- und lokale Entwicklungsprojekte laufen derzeit.",
                "• Verifizierte Behörden verfolgen alle Aktualisierungen und Veröffentlichungen.",
                "• Die Gemeinden werden ermutigt, die offiziellen Richtlinien zu überprüfen."
            ]
        }
        return "\n".join(fallbacks.get(lang, fallbacks["te"])[:4])

    bullets = []
    for art in articles:
        desc = art.get("description", "")
        if "." in desc:
            desc = desc.split(".")[0] + "."
        if desc:
            bullets.append(f"• {desc}")
            
    if not bullets:
        return "• Regional monitoring and local development projects are currently underway.\n• Verified authorities are tracking all updates.\n• Communities are encouraged to review official resources."
        
    return "\n".join(bullets[:4])

def _mock_deep_dive(article, language="en"):
    title = article.get("title", "")
    desc = article.get("description", "")
    
    templates = {
        "en": [
            f"Key Event: {title}.",
            f"Details: {desc[:120]}...",
            "Implications: Trusted reports confirm regional monitoring and development initiatives are underway."
        ],
        "te": [
            f"ప్రధాన సంఘటన: {title}.",
            f"వివరాలు: {desc[:120]}...",
            "ప్రభావం: ప్రాంతీయ పర్యవేక్షణ మరియు అభివృద్ధి కార్యక్రమాలు జరుగుతున్నట్లు విశ్వసనీయ నివేదికలు ధృవీకరిస్తున్నాయి."
        ],
        "es": [
            f"Evento clave: {title}.",
            f"Detalles: {desc[:120]}...",
            "Implicaciones: Informes oficiales confirman que las iniciativas de desarrollo regional están en marcha."
        ],
        "fr": [
            f"Événement clé: {title}.",
            f"Détails: {desc[:120]}...",
            "Implications: Des rapports officiels confirment le lancement de projets de développement locaux."
        ],
        "de": [
            f"Schlüsselereignis: {title}.",
            f"Einzelheiten: {desc[:120]}...",
            "Auswirkungen: Offizielle Berichte bestätigen, dass regionale Entwicklungsinitiativen eingeleitet wurden."
        ]
    }
    
    lang = language.lower()
    return templates.get(lang, templates["en"])

MOCK_TRANSLATIONS = {
    "te": {
        "ISRO Successfully Launches Next-Gen Climate and Weather Satellite": {
            "title": "ఇస్రో తదుపరి తరం వాతావరణ ఉపగ్రహాన్ని విజయవంతంగా ప్రయోగించింది",
            "description": "భారత అంతరిక్ష పరిశోధన సంస్థ పోలార్ ఆర్బిట్ మోహరింపును విజయవంతంగా పూర్తి చేసింది, ఇది ఉపఖండానికి విపత్తు హెచ్చరిక వ్యవస్థలను పెంచుతుంది."
        },
        "India Announces Major Policy Target: 500 GW Clean Energy by 2030": {
            "title": "భారతదేశం 2030 నాటికి 500 గిగావాట్ల స్వచ్ఛమైన ఇంధనాన్ని లక్ష్యంగా ప్రకటించింది",
            "description": "కేంద్ర ప్రభుత్వం పునరుత్పాదక ఇంధన ఉత్పత్తిని రెట్టింపు చేయడానికి ఆఫ్‌షోర్ విండ్ ఫారమ్‌లు మరియు సోలార్ పార్కులకు ప్రాధాన్యతనిస్తూ నవీకరించబడిన స్వచ్ఛమైన ఇంధన ప్రణాళికను విడుదల చేసింది."
        },
        "National Highway Network Expansion Speeds Up Rural Connectivity": {
            "title": "జాతీయ రహదారుల విస్తరణ గ్రామీణ అనుసంధానాన్ని వేగవంతం చేస్తుంది",
            "description": "రవాణా మంత్రిత్వ శాఖ వ్యవసాయ రాష్ట్రాలను నేరుగా జాతీయ పారిశ్రామిక మండలాలకు అనుసంధానించే నాలుగు ప్రధాన కారిడార్లను పూర్తి చేసినట్లు నివేదించింది."
        },
        "Tamil Nadu Government Announces Green Hydrogen Tech Corridor": {
            "title": "తమిళనాడు ప్రభుత్వం గ్రీన్ హైడ్రోజన్ టెక్ కారిడార్‌ను ప్రకటించింది",
            "description": "సౌర ఘటాలు మరియు గ్రీన్ హైడ్రోజన్ ట్యాంకులను తయారు చేయడానికి ట్యూటికోరిన్ మరియు కోయంబత్తూరులలో ప్రభుత్వ-ప్రైవేట్ భాగస్వామ్య ప్రాజెక్టును రాష్ట్ర మంత్రివర్గం ఆమోదించింది."
        },
        "New State Initiative Launches Digital Literacy Apps for Rural Schools": {
            "title": "గ్రామీణ పాఠశాలల కోసం డిజిటల్ అక్షరాస్యత యాప్‌లను ప్రారంభించిన రాష్ట్ర ప్రభుత్వం",
            "description": "తమిళనాడు విద్యాశాఖ ప్రాథమిక కోడింగ్ నేర్పించడానికి 2,000 ప్రభుత్వ పాఠశాలల్లో స్థానీకరించిన సాఫ్ట్‌వేర్ కోర్సులను ప్రవేశపెట్టింది."
        },
        "Maharashtra Unveils Smart Agriculture Subsidies for Farmers": {
            "title": "రైతుల కోసం మహారాష్ట్ర స్మార్ట్ వ్యవసాయ రాయితీలను ప్రకటించింది",
            "description": "కొత్త రాష్ట్ర పథకం విదర్భలోని చిన్న రైతులకు మైక్రో-డ్రిప్ నీటిపారుదల మరియు ఆటోమేటెడ్ వాతావరణ హెచ్చరిక వ్యవస్థలకు నిధులు సమకూరుస్తుంది."
        },
        "Expressway Connects Agricultural Hubs to Mumbai Shipping Ports": {
            "title": "వ్యవసాయ కేంద్రాలను ముంబై ఓడరేవులకు అనుసంధానించే ఎక్స్‌ప్రెస్‌వే",
            "description": "తాజా ఉత్పత్తుల రవాణా ఆలస్యాన్ని 12 గంటలు తగ్గించే హై-స్పీడ్ ట్రాన్సిట్ హైవే పూర్తయినట్లు రాష్ట్ర రహదారి అధికారం ధృవీకరించింది."
        },
        "Karnataka Startup Incentive Attracts Record Funding": {
            "title": "కర్ణాటక స్టార్టప్ ప్రోత్సాహకాలు రికార్డు స్థాయి పెట్టుబడులను ఆకర్షించాయి",
            "description": "పునర్వ్యవస్థీకరించబడిన రాష్ట్ర కార్యక్రమం టైర్-2 నగరాల్లో ఉన్న రోబోటిక్స్ మరియు క్లీన్-టెక్ స్టార్టప్‌ల కోసం సీడ్-రౌండ్ నిధులను భారీగా పెంచింది."
        },
        "State Forest Department Expands Carbon-Credit Reforestation Drives": {
            "title": "కర్ణాటక అటవీ శాఖ కార్బన్-క్రెడిట్ అడవుల పెంపకాన్ని విస్తరించింది",
            "description": "ఉపగ్రహ పర్యవేక్షణ ద్వారా ఎదుగుదల రేటును ట్రాక్ చేస్తూ పతనమైన పశ్చిమ కనుమల ప్రాంతాలలో కర్ణాటక 5 మిలియన్ల స్థానిక మొక్కలను నాటనుంది."
        },
        "Delhi Electric Vehicle Registrations Cross 20% Milestone": {
            "title": "ఢిల్లీలో ఎలక్ట్రిక్ వాహనాల రిజిస్ట్రేషన్లు 20 శాతం దాటాయి",
            "description": "స్థానిక రాయితీ కార్యక్రమాలు మరియు దట్టమైన ఛార్జింగ్ నెట్‌వర్క్ రాజధాని ప్రాంతంలో ఎలక్ట్రిక్ వాహనాల విక్రయాలను ఆల్-టైమ్ గరిష్ట స్థాయికి చేర్చాయి."
        },
        "Municipal Corporation Launches Decentralized Waste-to-Energy Plants": {
            "title": "ఢిల్లీ మునిసిపల్ కార్పొరేషన్ వికేంద్రీకృత వ్యర్థాల నుండి ఇంధన ప్లాంట్లను ప్రారంభించింది",
            "description": "స్థానిక వీధి దీపాలు మరియు నీటి పంపులకు విద్యుత్ సరఫరా చేయడానికి రూపొందించిన మూడు వ్యర్థాల శుద్ధి కేంద్రాల నిర్మాణాన్ని ఢిల్లీ మునిసిపల్ బృందాలు పూర్తి చేశాయి."
        },
        "Chennai Metro Phase 2 Tunneling Phase Reaches Key Milestone": {
            "title": "చెన్నై మెట్రో ఫేజ్ 2 టన్నెలింగ్ పనులు కీలక మైలురాయిని చేరుకున్నాయి",
            "description": "ఉత్తర చెన్నైని మధ్య శివారు ప్రాంతాలతో అనుసంధానించే కోర్ భూగర్భ కారిడార్ కోసం ఇంజనీరింగ్ బృందాలు షెడ్యూల్ కంటే ముందే డ్రిల్లింగ్ పూర్తి చేశాయి."
        },
        "Chennai Corporation Deploys Automated Eco-Restoration Systems in Lakes": {
            "title": "చెన్నై సరస్సుల పునరుద్ధరణ కోసం ఆటోమేటెడ్ వ్యవస్థల ఏర్పాటు",
            "description": "నీటి ఆక్సిజన్ స్థాయిలను మెరుగుపరచడానికి మరియు పట్టణ ప్రవాహాన్ని శుభ్రపరచడానికి మూడు ప్రధాన సరస్సులలో తేలియాడే బయో-ఫిల్టర్లు మరియు ఎరేటర్లను ప్రవేశపెట్టారు."
        },
        "Mumbai Coastal Road Southward Expansion Opens to Motorists next Week": {
            "title": "ముంబై కోస్టల్ రోడ్ సౌత్‌వర్డ్ విస్తరణ వచ్చే వారం ప్రారంభం",
            "description": "నారిమన్ పాయింట్ మరియు బాంద్రా మధ్య ప్రయాణ సమయాన్ని కోస్టల్ ఎక్స్‌ప్రెస్‌వే విస్తరణ సులభతరం చేస్తుందని మున్సిపల్ కార్పొరేషన్ ధృవీకరించింది."
        },
        "Mumbai suburban railway system upgrades signaling grids to boost speed": {
            "title": "రైళ్ల వేగాన్ని పెంచడానికి ముంబై సబర్బన్ రైల్వే సిగ్నలింగ్ వ్యవస్థల ఆధునీకరణ",
            "description": "కొత్త ఆటోమేటెడ్ సిగ్నలింగ్ సాంకేతికత ప్రయాణీకుల నిరీక్షణ సమయాన్ని తగ్గిస్తుంది మరియు పీక్ అవర్స్‌లో రైళ్లు ప్రతి 90 సెకన్లకు నడపడానికి అనుమతిస్తుంది."
        },
        "Bangalore Tech Hub Launches Carbon-Neutral Micro-Grid Utility": {
            "title": "బెంగళూరు టెక్ హబ్ కార్బన్-న్యూట్రల్ మైక్రో-గ్రిడ్ సేవలను ప్రారంభించింది",
            "description": "నగరం యొక్క ప్రధాన సాంకేతిక పార్క్ ఈ శీతాకాలం నుండి పూర్తిగా వికేంద్రీకృత సౌర విద్యుత్ గ్రిడ్‌లపై పనిచేస్తుంది, ఏటా 10,000 టన్నుల కార్బన్‌ను తగ్గిస్తుంది."
        },
        "Water Harvest Systems Made Mandatory for Commercial Buildings in Bangalore": {
            "title": "బెంగళూరు వాణిజ్య భవనాలలో వర్షపు నీటి నిల్వ వ్యవస్థలు తప్పనిసరి",
            "description": "భవిష్యత్ వేసవి నీటి కొరతను ఎదుర్కొనేందుకు స్మార్ట్ వర్షపు నీటి సేకరణ నిల్వ అవసరమయ్యే కొత్త మార్గదర్శకాలను మున్సిపల్ కార్పొరేషన్ జారీ చేసింది."
        },
        "New Delhi Smart City Project Restores Historic Central Gardens": {
            "title": "న్యూఢిల్లీ స్మార్ట్ సిటీ ప్రాజెక్ట్ చారిత్రాత్మక పార్కులను పునరుద్ధరించింది",
            "description": "పునరుద్ధరణ కార్యక్రమం చారిత్రాత్మక నగర పార్కుల నడక కారిడార్లను విజయవంతంగా పునరుద్ధరించింది, నీటి సంరక్షణ ట్యాంకులను జోడించింది."
        },
        "Delhi Cantonment Board Upgrades Public Health Centers with Smart Labs": {
            "title": "ఢిల్లీ కాంటోన్మెంట్ బోర్డ్ హెల్త్ సెంటర్లలో స్మార్ట్ ల్యాబ్‌ల ఏర్పాటు",
            "description": "ద్వితీయ సంరక్షణ క్లినిక్‌లలో 2 గంటల్లోగా రోగుల ఫోన్‌లకు నేరుగా రక్త పరీక్ష నివేదికలను అందించడానికి డిజిటల్ రోగనిర్ధారణ విభాగాలను బోర్డు ఏర్పాటు చేసింది."
        }
    }
}

def translate_articles(articles, target_language="en", api_key=None):
    """
    Translate titles and descriptions of the articles list into the target language.
    If no key is present, uses a static dictionary fallback for mock articles.
    """
    lang_lower = target_language.lower() if target_language else "en"
    if lang_lower == "en" or not articles:
        return articles
        
    key = api_key or os.getenv("GEMINI_API_KEY")
    
    if not key:
        return _translate_articles_mock(articles, lang_lower)
        
    try:
        import json
        genai.configure(api_key=key)
        model = genai.GenerativeModel("gemini-2.5-flash")
        
        to_translate = []
        for i, art in enumerate(articles):
            to_translate.append({
                "id": i,
                "title": art.get("title", ""),
                "description": art.get("description", "")
            })
            
        prompt = f"""
You are a professional translator. Translate the titles and descriptions of the following list of news articles into the language corresponding to: '{target_language}'.

Requirements:
1. Maintain exactly the same JSON array structure.
2. Return ONLY the valid translated JSON array of objects. Do NOT wrap it in markdown code blocks, do NOT write any explanation or introductory text. Just output the raw JSON array.
3. Translate the 'title' and 'description' values into the target language (e.g. Telugu) accurately, preserving names and technical terms where appropriate.

Articles to translate:
{json.dumps(to_translate, ensure_ascii=False)}

Translated JSON Array:
"""
        response = model.generate_content(prompt)
        text = response.text.strip()
        
        if text.startswith("```"):
            lines = text.split("\n")
            if lines[0].startswith("```"):
                lines = lines[1:]
            if lines[-1].startswith("```"):
                lines = lines[:-1]
            text = "\n".join(lines).strip()
            
        translated_data = json.loads(text)
        
        translated_articles = []
        for item in translated_data:
            idx = item.get("id")
            if idx is not None and 0 <= idx < len(articles):
                orig = articles[idx].copy()
                orig["title"] = item.get("title", orig["title"])
                orig["description"] = item.get("description", orig["description"])
                translated_articles.append(orig)
            else:
                translated_articles.append(articles[len(translated_articles)])
                
        if len(translated_articles) < len(articles):
            for i in range(len(translated_articles), len(articles)):
                translated_articles.append(articles[i])
                
        return translated_articles[:len(articles)]
    except Exception as e:
        print(f"Gemini translation error, falling back to mock: {e}")
        return _translate_articles_mock(articles, lang_lower)

def _translate_articles_mock(articles, language):
    lang_translations = MOCK_TRANSLATIONS.get(language, {})
    if not lang_translations:
        return articles
        
    translated = []
    for art in articles:
        orig_title = art.get("title", "")
        if orig_title in lang_translations:
            art_copy = art.copy()
            art_copy["title"] = lang_translations[orig_title]["title"]
            art_copy["description"] = lang_translations[orig_title]["description"]
            translated.append(art_copy)
        else:
            translated.append(art)
    return translated
