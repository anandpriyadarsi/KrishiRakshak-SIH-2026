"use strict";

const $ = (selector) => document.querySelector(selector);

const translations = {
  en: {
    checking: "Checking service",
    eyebrow: "Crop intelligence for practical action",
    heroLineOne: "See crop threats early.",
    heroLineTwo: "Verify before you act.",
    heroDescription: "Combine a crop photograph with live weather and optional measured soil data to prioritise field checks—without pretending the prototype replaces an expert.",
    classes: "model classes",
    crops: "supported crop types",
    signals: "combined signals",
    newCheck: "New field check",
    formTitle: "Analyse a crop image",
    timeHint: "Usually under one minute",
    imageLabel: "Crop photograph",
    uploadTitle: "Choose or capture one clear leaf image",
    uploadHint: "JPG, PNG, or WebP · maximum 8 MB",
    remove: "Remove",
    cropLabel: "Crop type",
    cropPlaceholder: "Let the model identify it",
    cropHelp: "Selecting the known crop helps flag model mismatches.",
    scenarioLabel: "Demo scenario",
    scenarioHelp: "This controls a labelled simulation; it does not inspect image symptoms.",
    locationLabel: "Farm location",
    locationPlaceholder: "Village, district, or PIN code",
    useLocation: "Use device location",
    locationHelp: "Used only when live weather is enabled. Coordinates are not saved in history.",
    weatherConsent: "Use this location to fetch current weather and a three-day forecast.",
    soilSummary: "Add measured soil data (optional)",
    soilNote: "Enter sensor or test values only. KrishiRakshak never guesses soil pH or moisture from a photo.",
    soilPh: "Soil pH",
    soilMoisture: "Soil moisture (%)",
    privacyNote: "The image is analysed in memory and is not stored. Only a compact result summary is kept in this browser’s private history.",
    analyse: "Analyse crop health",
    analysing: "Analysing crop health…",
    howKicker: "What the prototype does",
    howTitle: "Evidence first, claims second",
    stepOneTitle: "Checks image quality",
    stepOneText: "Flags dark, blurred, or very small photographs.",
    stepTwoTitle: "Runs image classification",
    stepTwoText: "Uses the optional PlantVillage model or an explicitly labelled demo scenario.",
    stepThreeTitle: "Adds live context",
    stepThreeText: "Weather and measured soil signals adjust follow-up urgency.",
    notYetTitle: "Not claimed in this version",
    notYetText: "No fake SMS delivery, no photo-derived soil readings, and no tonnes-per-hectare yield prediction.",
    resultKicker: "Field intelligence",
    resultTitle: "Screening result",
    imageFinding: "Image finding",
    quality: "Photo quality",
    earlyWarning: "Early-warning priority",
    weatherContext: "Weather context",
    nextActions: "Recommended next actions",
    alternatives: "Other model possibilities",
    yieldPressure: "Yield-protection indicator",
    limitations: "Limits and verification",
    englishResults: "Agronomic result text is currently provided in English.",
    historyKicker: "This device",
    historyTitle: "Recent crop checks",
    refresh: "Refresh",
    historyLoading: "Loading recent checks…",
    noHistory: "No crop checks have been saved on this device yet.",
    footerText: "Designed for responsible field screening—not final diagnosis.",
    locationRequest: "Requesting device location…",
    locationReady: "Coordinates are ready for live weather. They will not be saved in history.",
    locationFailed: "Location was unavailable. Enter a village, district, or PIN code instead.",
    needImage: "Choose a crop photograph first.",
    invalidImage: "Choose a JPG, PNG, or WebP image.",
    imageTooLarge: "The image is larger than 8 MB.",
    analysisComplete: "Crop check completed and saved to this device history.",
    serviceError: "The service could not be reached. Is the Python app running?",
  },
  hi: {
    checking: "सेवा की जाँच हो रही है",
    eyebrow: "व्यावहारिक कार्रवाई के लिए फसल जानकारी",
    heroLineOne: "फसल के खतरे जल्दी पहचानें।",
    heroLineTwo: "कार्रवाई से पहले पुष्टि करें।",
    heroDescription: "फसल की फोटो को लाइव मौसम और वैकल्पिक मापे गए मिट्टी डेटा से जोड़कर खेत की जाँच को प्राथमिकता दें—यह प्रोटोटाइप विशेषज्ञ का स्थान नहीं लेता।",
    classes: "मॉडल वर्ग",
    crops: "समर्थित फसल प्रकार",
    signals: "संयुक्त संकेत",
    newCheck: "नई खेत जाँच",
    formTitle: "फसल की फोटो का विश्लेषण करें",
    timeHint: "आमतौर पर एक मिनट से कम",
    imageLabel: "फसल की फोटो",
    uploadTitle: "एक साफ पत्ती की फोटो चुनें या लें",
    uploadHint: "JPG, PNG या WebP · अधिकतम 8 MB",
    remove: "हटाएँ",
    cropLabel: "फसल का प्रकार",
    cropPlaceholder: "मॉडल को पहचानने दें",
    cropHelp: "फसल चुनने से मॉडल की गलत पहचान पकड़ने में मदद मिलती है।",
    scenarioLabel: "डेमो स्थिति",
    scenarioHelp: "यह साफ-साफ चिन्हित सिमुलेशन है; यह फोटो के लक्षण नहीं पढ़ता।",
    locationLabel: "खेत का स्थान",
    locationPlaceholder: "गाँव, जिला या पिन कोड",
    useLocation: "डिवाइस स्थान लें",
    locationHelp: "केवल लाइव मौसम के लिए उपयोग होगा। निर्देशांक इतिहास में सेव नहीं होते।",
    weatherConsent: "वर्तमान मौसम और तीन दिन का पूर्वानुमान लेने के लिए इस स्थान का उपयोग करें।",
    soilSummary: "मापा हुआ मिट्टी डेटा जोड़ें (वैकल्पिक)",
    soilNote: "केवल सेंसर या परीक्षण का मान भरें। फोटो से मिट्टी का pH या नमी अनुमानित नहीं की जाती।",
    soilPh: "मिट्टी का pH",
    soilMoisture: "मिट्टी की नमी (%)",
    privacyNote: "फोटो मेमोरी में जाँची जाती है और सेव नहीं होती। केवल छोटा परिणाम-सार इस ब्राउज़र के निजी इतिहास में रखा जाता है।",
    analyse: "फसल स्वास्थ्य जाँचें",
    analysing: "फसल स्वास्थ्य की जाँच हो रही है…",
    howKicker: "प्रोटोटाइप क्या करता है",
    howTitle: "पहले प्रमाण, फिर दावा",
    stepOneTitle: "फोटो की गुणवत्ता जाँचता है",
    stepOneText: "बहुत अंधेरी, धुंधली या छोटी फोटो को चिन्हित करता है।",
    stepTwoTitle: "फोटो वर्गीकरण चलाता है",
    stepTwoText: "वैकल्पिक PlantVillage मॉडल या स्पष्ट डेमो स्थिति का उपयोग करता है।",
    stepThreeTitle: "लाइव संदर्भ जोड़ता है",
    stepThreeText: "मौसम और मापा हुआ मिट्टी डेटा जाँच की प्राथमिकता बदलते हैं।",
    notYetTitle: "इस संस्करण में दावा नहीं",
    notYetText: "नकली SMS, फोटो से मिट्टी माप या प्रति हेक्टेयर उपज भविष्यवाणी नहीं।",
    resultKicker: "खेत की जानकारी",
    resultTitle: "स्क्रीनिंग परिणाम",
    imageFinding: "फोटो निष्कर्ष",
    quality: "फोटो गुणवत्ता",
    earlyWarning: "प्रारंभिक चेतावनी प्राथमिकता",
    weatherContext: "मौसम संदर्भ",
    nextActions: "अगले सुझाए गए कदम",
    alternatives: "मॉडल की अन्य संभावनाएँ",
    yieldPressure: "उपज-सुरक्षा संकेत",
    limitations: "सीमाएँ और पुष्टि",
    englishResults: "कृषि परिणाम का पाठ अभी अंग्रेज़ी में दिया जाता है।",
    historyKicker: "यह डिवाइस",
    historyTitle: "हाल की फसल जाँच",
    refresh: "फिर लोड करें",
    historyLoading: "हाल की जाँच लोड हो रही है…",
    noHistory: "इस डिवाइस पर अभी कोई फसल जाँच सेव नहीं है।",
    footerText: "जिम्मेदार खेत स्क्रीनिंग के लिए—अंतिम निदान के लिए नहीं।",
    locationRequest: "डिवाइस का स्थान माँगा जा रहा है…",
    locationReady: "लाइव मौसम के लिए निर्देशांक तैयार हैं। वे इतिहास में सेव नहीं होंगे।",
    locationFailed: "स्थान नहीं मिला। गाँव, जिला या पिन कोड लिखें।",
    needImage: "पहले फसल की फोटो चुनें।",
    invalidImage: "JPG, PNG या WebP फोटो चुनें।",
    imageTooLarge: "फोटो 8 MB से बड़ी है।",
    analysisComplete: "फसल जाँच पूरी हुई और इस डिवाइस के इतिहास में सेव हुई।",
    serviceError: "सेवा से संपर्क नहीं हुआ। क्या Python ऐप चल रहा है?",
  },
  mr: {
    checking: "सेवा तपासत आहे",
    eyebrow: "व्यावहारिक कृतीसाठी पीक माहिती",
    heroLineOne: "पिकावरील धोके लवकर ओळखा.",
    heroLineTwo: "कृतीपूर्वी खात्री करा.",
    heroDescription: "पिकाचा फोटो, थेट हवामान आणि ऐच्छिक मोजलेली मातीची माहिती एकत्र करून शेत तपासणीला प्राधान्य द्या—हा नमुना तज्ज्ञांची जागा घेत नाही.",
    classes: "मॉडेल वर्ग",
    crops: "समर्थित पीक प्रकार",
    signals: "एकत्रित संकेत",
    newCheck: "नवीन शेत तपासणी",
    formTitle: "पिकाच्या फोटोचे विश्लेषण करा",
    timeHint: "साधारण एक मिनिटापेक्षा कमी",
    imageLabel: "पिकाचा फोटो",
    uploadTitle: "एक स्पष्ट पानाचा फोटो निवडा किंवा काढा",
    uploadHint: "JPG, PNG किंवा WebP · कमाल 8 MB",
    remove: "काढा",
    cropLabel: "पीक प्रकार",
    cropPlaceholder: "मॉडेलला ओळखू द्या",
    cropHelp: "ज्ञात पीक निवडल्याने मॉडेलची विसंगती दिसते.",
    scenarioLabel: "डेमो परिस्थिती",
    scenarioHelp: "हे स्पष्टपणे चिन्हांकित अनुकरण आहे; फोटोतील लक्षणे तपासत नाही.",
    locationLabel: "शेताचे ठिकाण",
    locationPlaceholder: "गाव, जिल्हा किंवा पिन कोड",
    useLocation: "उपकरणाचे ठिकाण वापरा",
    locationHelp: "फक्त थेट हवामानासाठी. निर्देशांक इतिहासात जतन होत नाहीत.",
    weatherConsent: "सध्याचे हवामान आणि तीन दिवसांचा अंदाज मिळवण्यासाठी हे ठिकाण वापरा.",
    soilSummary: "मोजलेली मातीची माहिती जोडा (ऐच्छिक)",
    soilNote: "फक्त सेन्सर किंवा चाचणी मूल्ये भरा. फोटोवरून मातीचा pH किंवा ओलावा अंदाज केला जात नाही.",
    soilPh: "मातीचा pH",
    soilMoisture: "मातीतील ओलावा (%)",
    privacyNote: "फोटो मेमरीत तपासला जातो व जतन होत नाही. फक्त निकालाचा लहान सारांश या ब्राउझरच्या खासगी इतिहासात राहतो.",
    analyse: "पीक आरोग्य तपासा",
    analysing: "पीक आरोग्य तपासत आहे…",
    howKicker: "नमुना काय करतो",
    howTitle: "प्रथम पुरावा, नंतर दावा",
    stepOneTitle: "फोटोची गुणवत्ता तपासतो",
    stepOneText: "गडद, धूसर किंवा खूप लहान फोटो ओळखतो.",
    stepTwoTitle: "प्रतिमा वर्गीकरण चालवतो",
    stepTwoText: "ऐच्छिक PlantVillage मॉडेल किंवा स्पष्ट डेमो परिस्थिती वापरतो.",
    stepThreeTitle: "थेट संदर्भ जोडतो",
    stepThreeText: "हवामान व मोजलेली मातीची माहिती तपासणीची तातडी बदलतात.",
    notYetTitle: "या आवृत्तीत दावा नाही",
    notYetText: "खोटे SMS, फोटोवरून माती मोजमाप किंवा हेक्टरी उत्पादन अंदाज नाही.",
    resultKicker: "शेत माहिती",
    resultTitle: "तपासणी निकाल",
    imageFinding: "प्रतिमा निष्कर्ष",
    quality: "फोटो गुणवत्ता",
    earlyWarning: "पूर्वसूचना प्राधान्य",
    weatherContext: "हवामान संदर्भ",
    nextActions: "सुचवलेली पुढील पावले",
    alternatives: "मॉडेलच्या इतर शक्यता",
    yieldPressure: "उत्पादन-संरक्षण संकेत",
    limitations: "मर्यादा आणि खात्री",
    englishResults: "कृषी निकालाचा मजकूर सध्या इंग्रजीत आहे.",
    historyKicker: "हे उपकरण",
    historyTitle: "अलीकडील पीक तपासण्या",
    refresh: "पुन्हा लोड करा",
    historyLoading: "तपासण्या लोड होत आहेत…",
    noHistory: "या उपकरणावर अजून तपासणी जतन नाही.",
    footerText: "जबाबदार शेत तपासणीसाठी—अंतिम निदानासाठी नाही.",
    locationRequest: "उपकरणाचे ठिकाण मागत आहे…",
    locationReady: "थेट हवामानासाठी निर्देशांक तयार आहेत.",
    locationFailed: "ठिकाण मिळाले नाही. गाव, जिल्हा किंवा पिन कोड लिहा.",
    needImage: "प्रथम पिकाचा फोटो निवडा.",
    invalidImage: "JPG, PNG किंवा WebP फोटो निवडा.",
    imageTooLarge: "फोटो 8 MB पेक्षा मोठा आहे.",
    analysisComplete: "पीक तपासणी पूर्ण झाली.",
    serviceError: "सेवा उपलब्ध नाही. Python अॅप सुरू आहे का?",
  },
  ta: {
    checking: "சேவை சரிபார்க்கப்படுகிறது",
    eyebrow: "நடைமுறை நடவடிக்கைக்கான பயிர் நுண்ணறிவு",
    heroLineOne: "பயிர் அபாயங்களை முன்கூட்டியே காணுங்கள்.",
    heroLineTwo: "செயல்படும் முன் உறுதிப்படுத்துங்கள்.",
    heroDescription: "பயிர் புகைப்படம், நேரடி வானிலை மற்றும் விருப்பமான அளவிடப்பட்ட மண் தரவை இணைத்து கள ஆய்வுக்கு முன்னுரிமை அளிக்கவும்—இது நிபுணருக்கு மாற்றாகாது.",
    classes: "மாதிரி வகுப்புகள்",
    crops: "ஆதரிக்கப்படும் பயிர்கள்",
    signals: "இணைந்த சைகைகள்",
    newCheck: "புதிய கள சோதனை",
    formTitle: "பயிர் படத்தை ஆய்வு செய்க",
    timeHint: "பொதுவாக ஒரு நிமிடத்திற்குள்",
    imageLabel: "பயிர் புகைப்படம்",
    uploadTitle: "தெளிவான இலைப் படத்தைத் தேர்ந்தெடுக்கவும் அல்லது எடுக்கவும்",
    uploadHint: "JPG, PNG அல்லது WebP · அதிகபட்சம் 8 MB",
    remove: "நீக்கு",
    cropLabel: "பயிர் வகை",
    cropPlaceholder: "மாதிரி கண்டறியட்டும்",
    cropHelp: "பயிரைத் தேர்வது மாதிரி முரண்பாட்டை கண்டறிய உதவும்.",
    scenarioLabel: "டெமோ நிலை",
    scenarioHelp: "இது குறிக்கப்பட்ட உருவகப்படுத்தல்; பட அறிகுறிகளை ஆய்வு செய்யாது.",
    locationLabel: "பண்ணை இருப்பிடம்",
    locationPlaceholder: "கிராமம், மாவட்டம் அல்லது பின் குறியீடு",
    useLocation: "சாதன இருப்பிடத்தைப் பயன்படுத்து",
    locationHelp: "நேரடி வானிலைக்கு மட்டும். ஆயத்தொலைவுகள் வரலாற்றில் சேமிக்கப்படாது.",
    weatherConsent: "தற்போதைய வானிலை மற்றும் மூன்று நாள் முன்னறிவிப்பைப் பெற இந்த இருப்பிடத்தைப் பயன்படுத்து.",
    soilSummary: "அளவிடப்பட்ட மண் தரவைச் சேர்க்கவும் (விருப்பம்)",
    soilNote: "சென்சார் அல்லது சோதனை மதிப்புகளை மட்டும் உள்ளிடவும். புகைப்படத்திலிருந்து மண் pH அல்லது ஈரப்பதம் ஊகிக்கப்படாது.",
    soilPh: "மண் pH",
    soilMoisture: "மண் ஈரப்பதம் (%)",
    privacyNote: "படம் நினைவகத்தில் ஆய்வு செய்யப்படுகிறது; சேமிக்கப்படாது. முடிவின் சுருக்கம் மட்டும் இந்த உலாவியின் தனிப்பட்ட வரலாற்றில் இருக்கும்.",
    analyse: "பயிர் ஆரோக்கியத்தை ஆய்வு செய்",
    analysing: "பயிர் ஆரோக்கியம் ஆய்வு செய்யப்படுகிறது…",
    howKicker: "முன்மாதிரி என்ன செய்கிறது",
    howTitle: "முதலில் ஆதாரம், பின்னர் கூற்று",
    stepOneTitle: "படத் தரத்தைச் சரிபார்க்கிறது",
    stepOneText: "இருண்ட, மங்கலான அல்லது மிகச் சிறிய படங்களை குறிக்கிறது.",
    stepTwoTitle: "பட வகைப்படுத்தலை இயக்குகிறது",
    stepTwoText: "விருப்ப PlantVillage மாதிரி அல்லது தெளிவாக குறிக்கப்பட்ட டெமோவைப் பயன்படுத்துகிறது.",
    stepThreeTitle: "நேரடி சூழலைச் சேர்க்கிறது",
    stepThreeText: "வானிலை மற்றும் அளவிடப்பட்ட மண் தரவு ஆய்வு அவசரத்தை மாற்றும்.",
    notYetTitle: "இந்த பதிப்பில் கூறப்படாதவை",
    notYetText: "போலி SMS, படத்திலிருந்து மண் அளவீடு அல்லது ஹெக்டேருக்கு மகசூல் கணிப்பு இல்லை.",
    resultKicker: "கள நுண்ணறிவு",
    resultTitle: "திரையிடல் முடிவு",
    imageFinding: "பட முடிவு",
    quality: "படத் தரம்",
    earlyWarning: "முன்னெச்சரிக்கை முன்னுரிமை",
    weatherContext: "வானிலை சூழல்",
    nextActions: "பரிந்துரைக்கப்பட்ட அடுத்த நடவடிக்கைகள்",
    alternatives: "மாதிரியின் பிற சாத்தியங்கள்",
    yieldPressure: "மகசூல் பாதுகாப்பு குறிகாட்டி",
    limitations: "வரம்புகள் மற்றும் உறுதிப்படுத்தல்",
    englishResults: "வேளாண் முடிவு உரை தற்போது ஆங்கிலத்தில் உள்ளது.",
    historyKicker: "இந்த சாதனம்",
    historyTitle: "சமீபத்திய பயிர் சோதனைகள்",
    refresh: "புதுப்பி",
    historyLoading: "சோதனைகள் ஏற்றப்படுகின்றன…",
    noHistory: "இந்த சாதனத்தில் இன்னும் சோதனைகள் சேமிக்கப்படவில்லை.",
    footerText: "பொறுப்பான களத் திரையிடலுக்கு—இறுதி நோயறிதலுக்கு அல்ல.",
    locationRequest: "சாதன இருப்பிடம் கேட்கப்படுகிறது…",
    locationReady: "நேரடி வானிலைக்கான ஆயத்தொலைவுகள் தயாராக உள்ளன.",
    locationFailed: "இருப்பிடம் கிடைக்கவில்லை. கிராமம், மாவட்டம் அல்லது பின் குறியீட்டை உள்ளிடவும்.",
    needImage: "முதலில் பயிர் புகைப்படத்தைத் தேர்ந்தெடுக்கவும்.",
    invalidImage: "JPG, PNG அல்லது WebP படத்தைத் தேர்ந்தெடுக்கவும்.",
    imageTooLarge: "படம் 8 MB-ஐ விட பெரியது.",
    analysisComplete: "பயிர் சோதனை முடிந்தது.",
    serviceError: "சேவையை அணுக முடியவில்லை. Python செயலி இயங்குகிறதா?",
  },
  te: {
    checking: "సేవను తనిఖీ చేస్తోంది",
    eyebrow: "ఆచరణాత్మక చర్య కోసం పంట సమాచారం",
    heroLineOne: "పంట ముప్పులను ముందే గుర్తించండి.",
    heroLineTwo: "చర్యకు ముందు నిర్ధారించండి.",
    heroDescription: "పంట ఫోటోను ప్రత్యక్ష వాతావరణం మరియు ఐచ్ఛికంగా కొలిచిన నేల డేటాతో కలిపి క్షేత్ర తనిఖీకి ప్రాధాన్యత ఇవ్వండి—ఇది నిపుణుడికి ప్రత్యామ్నాయం కాదు.",
    classes: "మోడల్ తరగతులు",
    crops: "మద్దతు ఉన్న పంటలు",
    signals: "కలిపిన సంకేతాలు",
    newCheck: "కొత్త క్షేత్ర తనిఖీ",
    formTitle: "పంట చిత్రాన్ని విశ్లేషించండి",
    timeHint: "సాధారణంగా ఒక నిమిషంలోపు",
    imageLabel: "పంట ఫోటో",
    uploadTitle: "స్పష్టమైన ఆకు చిత్రాన్ని ఎంచుకోండి లేదా తీయండి",
    uploadHint: "JPG, PNG లేదా WebP · గరిష్ఠం 8 MB",
    remove: "తొలగించు",
    cropLabel: "పంట రకం",
    cropPlaceholder: "మోడల్ గుర్తించనివ్వండి",
    cropHelp: "తెలిసిన పంటను ఎంచుకోవడం మోడల్ అసమతౌల్యాన్ని చూపుతుంది.",
    scenarioLabel: "డెమో పరిస్థితి",
    scenarioHelp: "ఇది స్పష్టంగా గుర్తించిన అనుకరణ; చిత్రం లక్షణాలను పరిశీలించదు.",
    locationLabel: "పొలం స్థానం",
    locationPlaceholder: "గ్రామం, జిల్లా లేదా పిన్ కోడ్",
    useLocation: "పరికర స్థానాన్ని వాడండి",
    locationHelp: "ప్రత్యక్ష వాతావరణానికి మాత్రమే. నిర్దేశాంకాలు చరిత్రలో నిల్వ కావు.",
    weatherConsent: "ప్రస్తుత వాతావరణం మరియు మూడు రోజుల అంచనాకు ఈ స్థానాన్ని వాడండి.",
    soilSummary: "కొలిచిన నేల డేటాను జోడించండి (ఐచ్ఛికం)",
    soilNote: "సెన్సార్ లేదా పరీక్ష విలువలను మాత్రమే నమోదు చేయండి. ఫోటో నుంచి నేల pH లేదా తేమను ఊహించదు.",
    soilPh: "నేల pH",
    soilMoisture: "నేల తేమ (%)",
    privacyNote: "చిత్రం మెమరీలో విశ్లేషించబడుతుంది; నిల్వ చేయబడదు. ఫలిత సారాంశం మాత్రమే ఈ బ్రౌజర్ వ్యక్తిగత చరిత్రలో ఉంటుంది.",
    analyse: "పంట ఆరోగ్యాన్ని విశ్లేషించండి",
    analysing: "పంట ఆరోగ్యాన్ని విశ్లేషిస్తోంది…",
    howKicker: "ప్రోటోటైప్ ఏమి చేస్తుంది",
    howTitle: "ముందు ఆధారం, తరువాత వాదన",
    stepOneTitle: "చిత్ర నాణ్యతను తనిఖీ చేస్తుంది",
    stepOneText: "చీకటి, మసక లేదా చాలా చిన్న చిత్రాలను గుర్తిస్తుంది.",
    stepTwoTitle: "చిత్ర వర్గీకరణను నడుపుతుంది",
    stepTwoText: "ఐచ్ఛిక PlantVillage మోడల్ లేదా గుర్తించిన డెమోను వాడుతుంది.",
    stepThreeTitle: "ప్రత్యక్ష సందర్భాన్ని జోడిస్తుంది",
    stepThreeText: "వాతావరణం మరియు కొలిచిన నేల సంకేతాలు తనిఖీ అత్యవసరతను మార్చుతాయి.",
    notYetTitle: "ఈ సంచికలో చెప్పనివి",
    notYetText: "నకిలీ SMS, ఫోటో నుంచి నేల కొలతలు లేదా హెక్టారుకు దిగుబడి అంచనా లేదు.",
    resultKicker: "క్షేత్ర సమాచారం",
    resultTitle: "స్క్రీనింగ్ ఫలితం",
    imageFinding: "చిత్ర ఫలితం",
    quality: "చిత్ర నాణ్యత",
    earlyWarning: "ముందస్తు హెచ్చరిక ప్రాధాన్యత",
    weatherContext: "వాతావరణ సందర్భం",
    nextActions: "సిఫారసు చేసిన తదుపరి చర్యలు",
    alternatives: "మోడల్ ఇతర అవకాశాలు",
    yieldPressure: "దిగుబడి రక్షణ సూచిక",
    limitations: "పరిమితులు మరియు నిర్ధారణ",
    englishResults: "వ్యవసాయ ఫలిత పాఠ్యం ప్రస్తుతం ఆంగ్లంలో ఉంది.",
    historyKicker: "ఈ పరికరం",
    historyTitle: "ఇటీవలి పంట తనిఖీలు",
    refresh: "రిఫ్రెష్",
    historyLoading: "తనిఖీలు లోడ్ అవుతున్నాయి…",
    noHistory: "ఈ పరికరంలో ఇంకా తనిఖీలు లేవు.",
    footerText: "బాధ్యతాయుత క్షేత్ర స్క్రీనింగ్ కోసం—తుది నిర్ధారణ కోసం కాదు.",
    locationRequest: "పరికర స్థానాన్ని అడుగుతోంది…",
    locationReady: "ప్రత్యక్ష వాతావరణానికి నిర్దేశాంకాలు సిద్ధంగా ఉన్నాయి.",
    locationFailed: "స్థానం దొరకలేదు. గ్రామం, జిల్లా లేదా పిన్ కోడ్ నమోదు చేయండి.",
    needImage: "ముందుగా పంట ఫోటోను ఎంచుకోండి.",
    invalidImage: "JPG, PNG లేదా WebP చిత్రాన్ని ఎంచుకోండి.",
    imageTooLarge: "చిత్రం 8 MB కంటే పెద్దది.",
    analysisComplete: "పంట తనిఖీ పూర్తయింది.",
    serviceError: "సేవ అందుబాటులో లేదు. Python యాప్ నడుస్తోందా?",
  },
  bn: {
    checking: "সেবা পরীক্ষা করা হচ্ছে",
    eyebrow: "বাস্তব পদক্ষেপের জন্য ফসলের তথ্য",
    heroLineOne: "ফসলের ঝুঁকি আগে দেখুন।",
    heroLineTwo: "পদক্ষেপের আগে যাচাই করুন।",
    heroDescription: "ফসলের ছবি, সরাসরি আবহাওয়া এবং ঐচ্ছিক মাপা মাটির তথ্য মিলিয়ে মাঠ পরিদর্শনের অগ্রাধিকার ঠিক করুন—এটি বিশেষজ্ঞের বিকল্প নয়।",
    classes: "মডেল শ্রেণি",
    crops: "সমর্থিত ফসল",
    signals: "সম্মিলিত সংকেত",
    newCheck: "নতুন মাঠ পরীক্ষা",
    formTitle: "ফসলের ছবি বিশ্লেষণ করুন",
    timeHint: "সাধারণত এক মিনিটের কম",
    imageLabel: "ফসলের ছবি",
    uploadTitle: "একটি পরিষ্কার পাতার ছবি বেছে নিন বা তুলুন",
    uploadHint: "JPG, PNG বা WebP · সর্বোচ্চ 8 MB",
    remove: "সরান",
    cropLabel: "ফসলের ধরন",
    cropPlaceholder: "মডেলকে শনাক্ত করতে দিন",
    cropHelp: "পরিচিত ফসল বাছলে মডেলের অমিল ধরা সহজ হয়।",
    scenarioLabel: "ডেমো পরিস্থিতি",
    scenarioHelp: "এটি স্পষ্টভাবে চিহ্নিত সিমুলেশন; ছবির লক্ষণ পরীক্ষা করে না।",
    locationLabel: "জমির অবস্থান",
    locationPlaceholder: "গ্রাম, জেলা বা পিন কোড",
    useLocation: "ডিভাইসের অবস্থান ব্যবহার করুন",
    locationHelp: "শুধু সরাসরি আবহাওয়ার জন্য। স্থানাঙ্ক ইতিহাসে রাখা হয় না।",
    weatherConsent: "বর্তমান আবহাওয়া ও তিন দিনের পূর্বাভাসের জন্য এই অবস্থান ব্যবহার করুন।",
    soilSummary: "মাপা মাটির তথ্য যোগ করুন (ঐচ্ছিক)",
    soilNote: "শুধু সেন্সর বা পরীক্ষার মান লিখুন। ছবি থেকে মাটির pH বা আর্দ্রতা অনুমান করা হয় না।",
    soilPh: "মাটির pH",
    soilMoisture: "মাটির আর্দ্রতা (%)",
    privacyNote: "ছবি মেমোরিতে বিশ্লেষিত হয় এবং সংরক্ষিত হয় না। ফলাফলের ছোট সারাংশ শুধু এই ব্রাউজারের ব্যক্তিগত ইতিহাসে থাকে।",
    analyse: "ফসলের স্বাস্থ্য বিশ্লেষণ করুন",
    analysing: "ফসলের স্বাস্থ্য বিশ্লেষণ হচ্ছে…",
    howKicker: "প্রোটোটাইপ যা করে",
    howTitle: "আগে প্রমাণ, পরে দাবি",
    stepOneTitle: "ছবির মান পরীক্ষা করে",
    stepOneText: "অন্ধকার, ঝাপসা বা খুব ছোট ছবি চিহ্নিত করে।",
    stepTwoTitle: "ছবি শ্রেণিবিন্যাস চালায়",
    stepTwoText: "ঐচ্ছিক PlantVillage মডেল বা চিহ্নিত ডেমো ব্যবহার করে।",
    stepThreeTitle: "সরাসরি প্রেক্ষাপট যোগ করে",
    stepThreeText: "আবহাওয়া ও মাপা মাটির তথ্য পরিদর্শনের জরুরিতা বদলে দেয়।",
    notYetTitle: "এই সংস্করণে দাবি করা হয়নি",
    notYetText: "নকল SMS, ছবি থেকে মাটির মাপ বা হেক্টরপ্রতি ফলনের পূর্বাভাস নেই।",
    resultKicker: "মাঠের তথ্য",
    resultTitle: "স্ক্রিনিং ফলাফল",
    imageFinding: "ছবির ফলাফল",
    quality: "ছবির মান",
    earlyWarning: "আগাম সতর্কতার অগ্রাধিকার",
    weatherContext: "আবহাওয়ার প্রেক্ষাপট",
    nextActions: "প্রস্তাবিত পরবর্তী পদক্ষেপ",
    alternatives: "মডেলের অন্য সম্ভাবনা",
    yieldPressure: "ফলন-সুরক্ষা সূচক",
    limitations: "সীমা ও যাচাই",
    englishResults: "কৃষি ফলাফলের লেখা বর্তমানে ইংরেজিতে দেওয়া হয়।",
    historyKicker: "এই ডিভাইস",
    historyTitle: "সাম্প্রতিক ফসল পরীক্ষা",
    refresh: "রিফ্রেশ",
    historyLoading: "পরীক্ষা লোড হচ্ছে…",
    noHistory: "এই ডিভাইসে এখনও কোনো পরীক্ষা সংরক্ষিত নেই।",
    footerText: "দায়িত্বশীল মাঠ স্ক্রিনিংয়ের জন্য—চূড়ান্ত রোগ নির্ণয়ের জন্য নয়।",
    locationRequest: "ডিভাইসের অবস্থান চাওয়া হচ্ছে…",
    locationReady: "সরাসরি আবহাওয়ার জন্য স্থানাঙ্ক প্রস্তুত।",
    locationFailed: "অবস্থান পাওয়া যায়নি। গ্রাম, জেলা বা পিন কোড লিখুন।",
    needImage: "আগে ফসলের ছবি বেছে নিন।",
    invalidImage: "JPG, PNG বা WebP ছবি বেছে নিন।",
    imageTooLarge: "ছবি 8 MB-এর বেশি।",
    analysisComplete: "ফসল পরীক্ষা সম্পন্ন হয়েছে।",
    serviceError: "সেবা পাওয়া যাচ্ছে না। Python অ্যাপ চলছে কি?",
  },
};

const state = {
  language: localStorage.getItem("krishi.language") || "en",
  clientId: getClientId(),
  file: null,
  objectUrl: null,
  coordinates: null,
  model: null,
};

function getClientId() {
  let value = localStorage.getItem("krishi.clientId");
  if (!value) {
    value = globalThis.crypto?.randomUUID?.() || `client-${Date.now()}-${Math.random().toString(16).slice(2)}`;
    localStorage.setItem("krishi.clientId", value);
  }
  return value;
}

function t(key) {
  return translations[state.language]?.[key] || translations.en[key] || key;
}

function translatePage() {
  document.documentElement.lang = state.language;
  document.querySelectorAll("[data-i18n]").forEach((element) => {
    element.textContent = t(element.dataset.i18n);
  });
  document.querySelectorAll("[data-i18n-placeholder]").forEach((element) => {
    element.placeholder = t(element.dataset.i18nPlaceholder);
  });
}

function showToast(message) {
  const toast = $("#toast");
  toast.textContent = message;
  toast.classList.add("show");
  window.clearTimeout(showToast.timer);
  showToast.timer = window.setTimeout(() => toast.classList.remove("show"), 3200);
}

function setModeBanner(model) {
  state.model = model;
  const banner = $("#modeBanner");
  const title = $("#modeTitle");
  const message = $("#modeMessage");
  const serviceState = $("#serviceState");
  const demoGroup = $("#demoScenarioGroup");

  banner.classList.remove("real", "error");
  serviceState.classList.remove("ready", "error");
  demoGroup.hidden = !["demo", "demo_fallback"].includes(model.active_mode);

  if (model.active_mode === "real") {
    banner.classList.add("real");
    title.textContent = "Real image model active";
    serviceState.classList.add("ready");
    serviceState.lastElementChild.textContent = "Real model active";
  } else if (model.active_mode === "pending") {
    title.textContent = "Real model will load on first analysis";
    serviceState.classList.add("ready");
    serviceState.lastElementChild.textContent = "Service ready";
  } else if (model.active_mode === "unavailable") {
    banner.classList.add("error");
    title.textContent = "Real image model unavailable";
    serviceState.classList.add("error");
    serviceState.lastElementChild.textContent = "Model unavailable";
  } else {
    title.textContent = model.active_mode === "demo_fallback" ? "Labelled demo fallback active" : "Labelled demo mode active";
    serviceState.classList.add("ready");
    serviceState.lastElementChild.textContent = "Demo mode";
  }
  message.textContent = model.message;
}

async function loadConfiguration() {
  try {
    const [healthResponse, cropsResponse] = await Promise.all([
      fetch("/api/health"),
      fetch("/api/crops"),
    ]);
    if (!healthResponse.ok || !cropsResponse.ok) throw new Error("Configuration request failed");
    const health = await healthResponse.json();
    const cropData = await cropsResponse.json();
    setModeBanner(health.model);

    const cropSelect = $("#cropSelect");
    cropData.crops.forEach((crop) => {
      const option = document.createElement("option");
      option.value = crop;
      option.textContent = crop;
      cropSelect.append(option);
    });
    const scenarioSelect = $("#demoScenario");
    cropData.demo_scenarios.forEach((scenario) => {
      const option = document.createElement("option");
      option.value = scenario.value;
      option.textContent = scenario.label;
      scenarioSelect.append(option);
    });
  } catch (error) {
    const serviceState = $("#serviceState");
    serviceState.classList.add("error");
    serviceState.lastElementChild.textContent = "Service offline";
    $("#modeBanner").classList.add("error");
    $("#modeTitle").textContent = "Application service unavailable";
    $("#modeMessage").textContent = t("serviceError");
  }
}

function clearImage() {
  state.file = null;
  if (state.objectUrl) URL.revokeObjectURL(state.objectUrl);
  state.objectUrl = null;
  $("#imageInput").value = "";
  $("#uploadPrompt").hidden = false;
  $("#imagePreview").hidden = true;
  $("#previewImage").removeAttribute("src");
}

function selectImage(file, setInput = false) {
  if (!file) return;
  const allowed = ["image/jpeg", "image/png", "image/webp"];
  if (!allowed.includes(file.type)) {
    showToast(t("invalidImage"));
    clearImage();
    return;
  }
  if (file.size > 8 * 1024 * 1024) {
    showToast(t("imageTooLarge"));
    clearImage();
    return;
  }
  if (setInput && globalThis.DataTransfer) {
    const transfer = new DataTransfer();
    transfer.items.add(file);
    $("#imageInput").files = transfer.files;
  }
  if (state.objectUrl) URL.revokeObjectURL(state.objectUrl);
  state.file = file;
  state.objectUrl = URL.createObjectURL(file);
  $("#previewImage").src = state.objectUrl;
  $("#previewName").textContent = file.name;
  $("#previewMeta").textContent = `${(file.size / 1024 / 1024).toFixed(2)} MB`;
  $("#uploadPrompt").hidden = true;
  $("#imagePreview").hidden = false;
}

function setupUpload() {
  const input = $("#imageInput");
  const zone = $("#uploadZone");
  input.addEventListener("change", () => selectImage(input.files[0]));
  $("#removeImage").addEventListener("click", clearImage);

  ["dragenter", "dragover"].forEach((eventName) => {
    zone.addEventListener(eventName, (event) => {
      event.preventDefault();
      zone.classList.add("dragging");
    });
  });
  ["dragleave", "drop"].forEach((eventName) => {
    zone.addEventListener(eventName, (event) => {
      event.preventDefault();
      zone.classList.remove("dragging");
    });
  });
  zone.addEventListener("drop", (event) => selectImage(event.dataTransfer.files[0], true));
}

function setupLocation() {
  $("#locateButton").addEventListener("click", () => {
    const status = $("#locationStatus");
    if (!navigator.geolocation) {
      status.textContent = t("locationFailed");
      return;
    }
    status.textContent = t("locationRequest");
    navigator.geolocation.getCurrentPosition(
      (position) => {
        state.coordinates = {
          latitude: position.coords.latitude,
          longitude: position.coords.longitude,
        };
        if (!$("#location").value.trim()) $("#location").value = "Device coordinates";
        status.textContent = t("locationReady");
      },
      () => {
        state.coordinates = null;
        status.textContent = t("locationFailed");
      },
      { enableHighAccuracy: false, timeout: 9000, maximumAge: 300000 },
    );
  });
}

function addTextList(container, values, ordered = false) {
  container.replaceChildren();
  values.forEach((value) => {
    const item = document.createElement("li");
    item.textContent = value;
    container.append(item);
  });
  if (!values.length && !ordered) {
    const item = document.createElement("li");
    item.textContent = "No alternatives returned.";
    container.append(item);
  }
}

function renderWeather(weather) {
  const values = $("#weatherValues");
  values.replaceChildren();
  if (weather.status !== "live") {
    $("#weatherSource").textContent = weather.status || "unavailable";
    $("#weatherLocation").textContent = "Live weather not included";
    $("#weatherMessage").textContent = weather.message || "No live weather data was returned.";
    return;
  }

  $("#weatherSource").textContent = weather.source;
  $("#weatherLocation").textContent = weather.location.label;
  const metrics = [
    [`${weather.current.temperature_c ?? "—"} °C`, "Temperature"],
    [`${weather.current.relative_humidity_pct ?? "—"}%`, "Humidity"],
    [`${weather.current.precipitation_mm ?? "—"} mm`, "Precipitation"],
  ];
  metrics.forEach(([value, label]) => {
    const card = document.createElement("div");
    card.className = "weather-value";
    const strong = document.createElement("strong");
    strong.textContent = value;
    const span = document.createElement("span");
    span.textContent = label;
    card.append(strong, span);
    values.append(card);
  });
  const rainChance = Math.max(...(weather.forecast.precipitation_probability_max_pct || []).filter((value) => Number.isFinite(value)), 0);
  $("#weatherMessage").textContent = `Highest forecast rain probability over three days: ${rainChance}%.`;
}

function renderResult(result) {
  const diagnosis = result.diagnosis;
  const warning = result.early_warning;
  const healthy = diagnosis.status === "healthy";

  $("#results").hidden = false;
  const riskBadge = $("#riskBadge");
  riskBadge.className = `risk-badge ${warning.level}`;
  riskBadge.textContent = `${warning.level} risk`;

  const sourceBadge = $("#sourceBadge");
  const simulated = diagnosis.confidence_is_simulated;
  sourceBadge.className = `source-badge${simulated ? " simulated" : ""}`;
  sourceBadge.textContent = simulated ? "simulated" : "real model";

  const icon = $("#diagnosisIcon");
  icon.className = `diagnosis-icon${healthy ? " healthy" : ""}`;
  icon.textContent = healthy ? "✓" : "!";
  $("#diagnosisName").textContent = `${diagnosis.crop} — ${diagnosis.disease}`;
  $("#diagnosisMeta").textContent = `${simulated ? "Simulated" : "Model"} confidence ${diagnosis.confidence}%`;
  $("#diagnosisSummary").textContent = diagnosis.summary;
  $("#qualityValue").textContent = `${result.image_quality.label.replaceAll("_", " ")} · ${result.image_quality.score}/100`;

  const warnings = $("#warningList");
  warnings.replaceChildren();
  result.warnings.forEach((text) => {
    const item = document.createElement("div");
    item.className = "warning-item";
    item.textContent = text;
    warnings.append(item);
  });

  $("#riskScore").textContent = `${warning.score}/100`;
  $("#riskPriority").textContent = warning.priority;
  $("#riskDisclaimer").textContent = warning.disclaimer;
  $("#pestSignal").textContent = warning.pest_signal;
  const factorList = $("#factorList");
  factorList.replaceChildren();
  warning.factors.slice(0, 5).forEach((factor) => {
    const row = document.createElement("div");
    row.className = "factor-item";
    const label = document.createElement("span");
    label.textContent = factor.label;
    const impact = document.createElement("strong");
    impact.textContent = factor.impact > 0 ? `+${factor.impact}` : `${factor.impact}`;
    row.append(label, impact);
    factorList.append(row);
  });

  renderWeather(result.weather);
  addTextList($("#actionList"), diagnosis.actions, true);
  addTextList(
    $("#alternativeList"),
    diagnosis.alternatives.map((item) => `${item.label} (${item.confidence}%)`),
  );

  $("#yieldLevel").textContent = warning.yield_risk.level;
  $("#yieldLabel").textContent = warning.yield_risk.label;
  $("#yieldMessage").textContent = warning.yield_risk.message;
  $("#modelLimitation").textContent = diagnosis.limitation;
  $("#resultDisclaimer").textContent = result.disclaimer;

  if (["demo", "demo_fallback"].includes(diagnosis.source) && state.model) {
    setModeBanner({ ...state.model, active_mode: diagnosis.source, message: diagnosis.limitation });
  }
  $("#results").scrollIntoView({ behavior: "smooth", block: "start" });
}

async function submitAnalysis(event) {
  event.preventDefault();
  if (!state.file) {
    showToast(t("needImage"));
    $("#uploadZone").scrollIntoView({ behavior: "smooth", block: "center" });
    return;
  }

  const button = $("#analyseButton");
  const buttonLabel = button.firstElementChild;
  button.disabled = true;
  buttonLabel.textContent = t("analysing");

  const formData = new FormData($("#analysisForm"));
  formData.set("image", state.file, state.file.name);
  formData.set("weather_enabled", String($("#weatherEnabled").checked));
  if (state.coordinates) {
    formData.set("latitude", String(state.coordinates.latitude));
    formData.set("longitude", String(state.coordinates.longitude));
  }

  try {
    const response = await fetch("/api/analyse", {
      method: "POST",
      headers: { "X-Client-ID": state.clientId },
      body: formData,
    });
    const data = await response.json().catch(() => ({ error: "The server returned an unreadable response." }));
    if (!response.ok) throw new Error(data.error || "Analysis failed.");
    renderResult(data);
    showToast(t("analysisComplete"));
    await loadHistory();
  } catch (error) {
    showToast(error.message || t("serviceError"));
  } finally {
    button.disabled = false;
    buttonLabel.textContent = t("analyse");
  }
}

async function loadHistory() {
  const historyList = $("#historyList");
  try {
    const response = await fetch("/api/history", {
      headers: { "X-Client-ID": state.clientId },
    });
    if (!response.ok) throw new Error("History request failed");
    const data = await response.json();
    historyList.replaceChildren();
    if (!data.history.length) {
      const empty = document.createElement("p");
      empty.className = "empty-state";
      empty.textContent = t("noHistory");
      historyList.append(empty);
      return;
    }
    data.history.forEach((entry) => {
      const article = document.createElement("article");
      article.className = "history-item";
      const copy = document.createElement("div");
      const name = document.createElement("strong");
      name.textContent = `${entry.crop} — ${entry.disease}`;
      const meta = document.createElement("span");
      const source = entry.source.includes("demo") ? "simulated" : "model";
      meta.textContent = `${entry.filename}${entry.location ? ` · ${entry.location}` : ""} · ${source}`;
      const time = document.createElement("time");
      time.className = "history-time";
      time.dateTime = entry.created_at;
      time.textContent = new Date(entry.created_at).toLocaleString();
      copy.append(name, meta, time);
      const risk = document.createElement("span");
      risk.className = "history-risk";
      risk.textContent = `${entry.risk_level} risk`;
      article.append(copy, risk);
      historyList.append(article);
    });
  } catch (error) {
    historyList.replaceChildren();
    const empty = document.createElement("p");
    empty.className = "empty-state";
    empty.textContent = "Recent checks could not be loaded.";
    historyList.append(empty);
  }
}

function initialise() {
  $("#language").value = translations[state.language] ? state.language : "en";
  state.language = $("#language").value;
  translatePage();
  $("#language").addEventListener("change", (event) => {
    state.language = event.target.value;
    localStorage.setItem("krishi.language", state.language);
    translatePage();
  });
  setupUpload();
  setupLocation();
  $("#analysisForm").addEventListener("submit", submitAnalysis);
  $("#refreshHistory").addEventListener("click", loadHistory);
  loadConfiguration();
  loadHistory();
}

document.addEventListener("DOMContentLoaded", initialise);
