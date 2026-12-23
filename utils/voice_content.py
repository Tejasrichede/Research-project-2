"""All words the assistant speaks, and the answers it understands.
No digits here: the MMS speech models silently skip them."""

LANG_CODE = {"English": "en", "Hindi": "hi", "Telugu": "te"}

UI = {
    "English": {
        "title": "Talk to the Farm Assistant", "start": "▶ Start", "record": "Press the mic, speak, then press stop",
        "back": "⬅ Previous question", "restart": "🔄 Start again", "tap": "Cannot speak? Tap your answer",
        "heard": "You said", "wait": "Please wait...", "replay": "🔊 Play again",
    },
    "Hindi": {
        "title": "खेती सहायक से बात करें", "start": "▶ शुरू करें", "record": "माइक दबाएँ, बोलें, फिर रोकें",
        "back": "⬅ पिछला सवाल", "restart": "🔄 फिर से शुरू करें", "tap": "बोल नहीं सकते? जवाब दबाएँ",
        "heard": "आपने कहा", "wait": "कृपया रुकें...", "replay": "🔊 फिर सुनें",
    },
    "Telugu": {
        "title": "వ్యవసాయ సహాయకునితో మాట్లాడండి", "start": "▶ ప్రారంభించండి", "record": "మైక్ నొక్కి, మాట్లాడి, ఆపండి",
        "back": "⬅ ముందు ప్రశ్న", "restart": "🔄 మళ్ళీ మొదలుపెట్టండి", "tap": "మాట్లాడలేరా? జవాబు నొక్కండి",
        "heard": "మీరు చెప్పింది", "wait": "దయచేసి ఆగండి...", "replay": "🔊 మళ్ళీ వినండి",
    },
}

SAY = {
    "English": {
        "hello": "Hello farmer. I will ask you some questions.",
        "retry": "Sorry, I did not understand. Please say it again.",
    },
    "Hindi": {
        "hello": "नमस्ते किसान भाई। मैं आपसे कुछ सवाल पूछूँगा।",
        "retry": "माफ़ कीजिए, मैं समझ नहीं पाया। कृपया फिर से बोलिए।",
    },
    "Telugu": {
        "hello": "నమస్కారం రైతు గారు. నేను కొన్ని ప్రశ్నలు అడుగుతాను.",
        "retry": "క్షమించండి, నాకు అర్థం కాలేదు. దయచేసి మళ్ళీ చెప్పండి.",
    },
}


def _opt(value, en, hi, te):
    """value, then the words accepted per language. First word is the button label."""
    return {"value": value, "English": en, "Hindi": hi, "Telugu": te}


_LEVELS = [
    _opt("low", ["low", "less", "little"], ["कम", "थोड़ा", "थोड़ी"], ["తక్కువ", "కొంచెం"]),
    _opt("medium", ["medium", "normal", "average"], ["मध्यम", "सामान्य", "ठीक"], ["మధ్యస్థం", "మధ్యస్తం", "మామూలు", "సాధారణ"]),
    _opt("high", ["high", "more", "heavy", "lot"], ["ज्यादा", "ज़्यादा", "अधिक", "बहुत"], ["ఎక్కువ", "చాలా", "అధికం"]),
]

# value, English, Hindi, Telugu
_NUMBERS = [
    (1, ["one"], ["एक"], ["ఒకటి"]), (2, ["two"], ["दो"], ["రెండు"]), (3, ["three"], ["तीन"], ["మూడు"]),
    (4, ["four"], ["चार"], ["నాలుగు"]), (5, ["five"], ["पांच"], ["ఐదు", "అయిదు"]), (6, ["six"], ["छह", "छः"], ["ఆరు"]),
    (7, ["seven"], ["सात"], ["ఏడు"]), (8, ["eight"], ["आठ"], ["ఎనిమిది"]), (9, ["nine"], ["नौ"], ["తొమ్మిది"]),
    (10, ["ten"], ["दस"], ["పది"]),
]
# exact=True: whole words only, because एकड़ (acre) starts with एक (one).
_AREA = [_opt(n, en + [str(n)], hi + [str(n)], te + [str(n)]) | {"exact": True} for n, en, hi, te in _NUMBERS]


def _q(key, en, hi, te, options):
    return {"key": key, "English": en, "Hindi": hi, "Telugu": te, "options": options}


QUESTIONS = [
    _q("crop", "Which crop will you grow? Rice, wheat, maize, millet, sorghum, or pulses?",
       "आप कौन सी फसल उगाएँगे? धान, गेहूँ, मक्का, बाजरा, ज्वार, या दाल?",
       "మీరు ఏ పంట వేస్తారు? వరి, గోధుమ, మొక్కజొన్న, సజ్జలు, జొన్నలు, లేదా పప్పులు?",
       [_opt("Rice", ["rice", "paddy"], ["धान", "चावल"], ["వరి", "బియ్యం"]),
        _opt("Wheat", ["wheat"], ["गेहूं"], ["గోధుమ"]),
        _opt("Maize", ["maize", "corn"], ["मक्का", "मकई"], ["మొక్కజొన్న", "మొక్క జొన్న"]),
        _opt("Millet", ["millet", "millets", "bajra"], ["बाजरा"], ["సజ్జ"]),
        _opt("Sorghum", ["sorghum", "jowar"], ["ज्वार"], ["జొన్న"]),
        _opt("Pulses", ["pulses", "pulse", "dal"], ["दाल"], ["పప్పు", "అపరాలు"])]),
    _q("area", "How many acres is your farm? Say a number from one to ten.",
       "आपका खेत कितने एकड़ का है? एक से दस तक कोई संख्या बोलिए।",
       "మీ పొలం ఎన్ని ఎకరాలు? ఒకటి నుండి పది వరకు ఒక సంఖ్య చెప్పండి.", _AREA),
    _q("season", "Which season is it? Kharif, rabi, or summer?",
       "कौन सा मौसम है? खरीफ, रबी, या गर्मी?",
       "ఏ కాలం? ఖరీఫ్, రబీ, లేదా వేసవి?",
       [_opt("Kharif", ["kharif", "rainy", "monsoon"], ["खरीफ", "बारिश"], ["ఖరీఫ్", "వర్షాకాలం", "వానాకాలం"]),
        _opt("Rabi", ["rabi", "winter"], ["रबी", "सर्दी"], ["రబీ", "యాసంగి", "చలికాలం"]),
        _opt("Summer", ["summer"], ["गर्मी", "जायद"], ["వేసవి", "ఎండాకాలం"])]),
    _q("soil", "What type of soil do you have? Loamy, sandy, clay, or silty?",
       "आपकी मिट्टी कैसी है? दोमट, रेतीली, चिकनी, या गाद वाली?",
       "మీ నేల ఏ రకం? లోమీ, ఇసుక, బంకమట్టి, లేదా ఒండ్రు?",
       [_opt("Loamy", ["loamy", "loam"], ["दोमट"], ["లోమీ", "గరప"]),
        _opt("Sandy", ["sandy", "sand"], ["रेतीली", "बलुई", "रेत"], ["ఇసుక"]),
        _opt("Clay", ["clay"], ["चिकनी"], ["బంక", "నల్లరేగడి"]),
        _opt("Silty", ["silty", "silt"], ["गाद"], ["ఒండ్రు"])]),
    _q("irrigation", "How do you water the field? Drip, flood, sprinkler, or only rain?",
       "आप खेत में पानी कैसे देते हैं? ड्रिप, बाढ़ सिंचाई, फव्वारा, या सिर्फ बारिश?",
       "పొలానికి నీరు ఎలా ఇస్తారు? డ్రిప్, పారుదల, స్ప్రింక్లర్, లేదా వర్షం మాత్రమే?",
       [_opt("Drip", ["drip"], ["ड्रिप", "टपक"], ["డ్రిప్", "బిందు"]),
        _opt("Flood", ["flood", "canal"], ["बाढ़", "नहर"], ["పారుదల", "కాలువ"]),
        _opt("Sprinkler", ["sprinkler"], ["फव्वारा", "स्प्रिंकलर"], ["స్ప్రింక్లర్", "తుంపర"]),
        _opt("Rainfed", ["rain", "rainfed"], ["बारिश", "वर्षा"], ["వర్షం", "వాన"])]),
    _q("rain", "How much rain does your area get? Low, medium, or high?",
       "आपके इलाके में बारिश कितनी होती है? कम, मध्यम, या ज्यादा?",
       "మీ ప్రాంతంలో వర్షం ఎంత పడుతుంది? తక్కువ, మధ్యస్థం, లేదా ఎక్కువ?", _LEVELS),
    _q("heat", "How hot is your area? Low, medium, or high?",
       "आपके इलाके में गर्मी कितनी होती है? कम, मध्यम, या ज्यादा?",
       "మీ ప్రాంతంలో వేడి ఎంత ఉంటుంది? తక్కువ, మధ్యస్థం, లేదా ఎక్కువ?", _LEVELS),
    _q("humidity", "How much moisture is in the air? Low, medium, or high?",
       "हवा में नमी कितनी है? कम, मध्यम, या ज्यादा?",
       "గాలిలో తేమ ఎంత? తక్కువ, మధ్యస్థం, లేదా ఎక్కువ?", _LEVELS),
    _q("fertilizer", "How much fertilizer do you use? Low, medium, or high?",
       "आप कितनी खाद डालते हैं? कम, मध्यम, या ज्यादा?",
       "మీరు ఎరువు ఎంత వేస్తారు? తక్కువ, మధ్యస్థం, లేదా ఎక్కువ?", _LEVELS),
    _q("previous", "How was your last harvest? Low, medium, or high?",
       "आपकी पिछली पैदावार कैसी थी? कम, मध्यम, या ज्यादा?",
       "మీ గత దిగుబడి ఎలా ఉంది? తక్కువ, మధ్యస్థం, లేదా ఎక్కువ?", _LEVELS),
]

RISK = {
    "English": {"Low": "Your risk level is low.", "Medium": "Your risk level is medium.", "High": "Your risk level is high. Please be careful."},
    "Hindi": {"Low": "आपका जोखिम स्तर कम है।", "Medium": "आपका जोखिम स्तर मध्यम है।", "High": "आपका जोखिम स्तर ज्यादा है। कृपया सावधान रहें।"},
    "Telugu": {"Low": "మీ ప్రమాద స్థాయి తక్కువ.", "Medium": "మీ ప్రమాద స్థాయి మధ్యస్థం.", "High": "మీ ప్రమాద స్థాయి ఎక్కువ. జాగ్రత్తగా ఉండండి."},
}
DEMAND = {
    "English": {"Low": "Market demand is low.", "Medium": "Market demand is medium.", "High": "Market demand is high."},
    "Hindi": {"Low": "बाज़ार में माँग कम है।", "Medium": "बाज़ार में माँग मध्यम है।", "High": "बाज़ार में माँग ज्यादा है।"},
    "Telugu": {"Low": "మార్కెట్ డిమాండ్ తక్కువగా ఉంది.", "Medium": "మార్కెట్ డిమాండ్ మధ్యస్థంగా ఉంది.", "High": "మార్కెట్ డిమాండ్ ఎక్కువగా ఉంది."},
}
TIPS_INTRO = {"English": "My suggestions are.", "Hindi": "मेरे सुझाव ये हैं।", "Telugu": "నా సూచనలు ఇవి."}
TEST_NOTE = {
    "English": "This is only a test estimate. Please ask an agriculture officer before deciding.",
    "Hindi": "यह सिर्फ़ एक परीक्षण अनुमान है। फ़ैसला लेने से पहले कृषि अधिकारी से पूछें।",
    "Telugu": "ఇది కేవలం పరీక్ష అంచనా. నిర్ణయం తీసుకునే ముందు వ్యవసాయ అధికారిని అడగండి.",
}
TIPS = {
    "water": {"English": "Rain is low, so plan extra water for the field.",
              "Hindi": "बारिश कम है, इसलिए खेत के लिए अतिरिक्त पानी का इंतज़ाम करें।",
              "Telugu": "వర్షం తక్కువ, కాబట్టి పొలానికి అదనపు నీరు ఏర్పాటు చేయండి."},
    "drip": {"English": "Think about drip irrigation to save water.",
             "Hindi": "पानी बचाने के लिए ड्रिप सिंचाई अपनाने पर विचार करें।",
             "Telugu": "నీరు ఆదా చేయడానికి డ్రిప్ పద్ధతి గురించి ఆలోచించండి."},
    "heat": {"English": "It is hot, so cover the soil with straw to keep it moist.",
             "Hindi": "गर्मी ज्यादा है, इसलिए नमी बचाने के लिए मिट्टी को पुआल से ढकें।",
             "Telugu": "వేడి ఎక్కువ, కాబట్టి తేమ కాపాడటానికి నేలను గడ్డితో కప్పండి."},
    "pest": {"English": "Moist air brings pests and disease, so check the crop often.",
             "Hindi": "नमी से कीट और रोग आते हैं, इसलिए फसल को बार बार देखें।",
             "Telugu": "తేమ వల్ల పురుగులు, తెగుళ్ళు వస్తాయి, కాబట్టి పంటను తరచుగా గమనించండి."},
    "soil": {"English": "Test your soil before adding fertilizer.",
             "Hindi": "खाद डालने से पहले मिट्टी की जाँच कराएँ।",
             "Telugu": "ఎరువు వేసే ముందు మట్టి పరీక్ష చేయించండి."},
    "keep": {"English": "Keep following your good farming practices.",
             "Hindi": "अपने अच्छे खेती के तरीके जारी रखें।",
             "Telugu": "మీ మంచి సాగు పద్ధతులను కొనసాగించండి."},
}
