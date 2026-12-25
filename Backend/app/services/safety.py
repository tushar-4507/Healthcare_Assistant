import re

PATTERN = re.compile(
    r"chest (pain|pressure)|pain in (my |the )?chest|can.?t breathe|cannot breathe|not breathing|"
    r"(difficulty|trouble|hard to) ?(in )?breath|short(ness)? of breath|(heavy|severe) bleeding|bleeding (heavily|a lot)|"
    r"unconscious|fainted|heart attack|stroke|seizure|suicid|kill myself|poison|"
    r"सीने में (तेज़? )?दर्द|छाती में दर्द|सांस (लेने )?(में )?(तकलीफ|दिक्कत|नहीं)|बेहोश|(बहुत|ज़्यादा) खून|आत्महत्या|"
    r"छातीत (खूप )?(दुख|वेदना)|श्वास (घेता|घ्यायला)|दम लागत|बेशुद्ध|रक्तस्त्राव|"
    r"(seene|chhati|chati) (me|mein|madhe) (dard|dukh)|saans (nahi|lene)",
    re.IGNORECASE)

MESSAGE = ("🚨 Get medical help now. Call 112 or go to the nearest hospital.\n"
           "तुरंत मदद लें: 112 पर कॉल करें।\n"
           "त्वरित मदत घ्या: 112 वर कॉल करा.\n"
           "Thoughts of self-harm? Call Tele-MANAS: 14416.\n\n")

def is_emergency(text):
    return bool(PATTERN.search(text))
