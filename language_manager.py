# language_manager.py - Multilingual Support
import re
import logging

logger = logging.getLogger(__name__)

class LanguageManager:
    def __init__(self):
        self.supported_languages = {
            'en': 'English',
            'hi': 'हिंदी (Hindi)',
            'bn': 'বাংলা (Bengali)', 
            'te': 'తెలుగు (Telugu)',
            'ta': 'தமிழ் (Tamil)',
            'gu': 'ગુજરાતી (Gujarati)',
            'mr': 'मराठी (Marathi)',
            'kn': 'ಕನ್ನಡ (Kannada)'
        }
        
        # Language detection patterns
        self.language_patterns = {
            'hi': [
                'बुखार', 'सिरदर्द', 'खांसी', 'पेट', 'दर्द', 'बीमार', 'डॉक्टर', 
                'दवा', 'तबीयत', 'मदद', 'सहायता', 'नमस्ते', 'धन्यवाद',
                'है', 'में', 'को', 'का', 'की', 'से', 'पर'
            ],
            'bn': [
                'জ্বর', 'মাথাব্যথা', 'কাশি', 'পেট', 'ব্যথা', 'অসুস্থ', 'ডাক্তার',
                'ওষুধ', 'সাহায্য', 'নমস্কার', 'ধন্যবাদ', 'আছে', 'এর', 'তে'
            ],
            'te': [
                'జ్వరం', 'తలనొప్పి', 'దగ్గు', 'కడుపు', 'నొప్పి', 'అనారోగ్యం', 'వైద్యుడు',
                'మందు', 'సహాయం', 'నమస్కారం', 'ధన్యవాదాలు', 'లో', 'కు', 'తో'
            ],
            'ta': [
                'காய்ச்சல்', 'தலைவலி', 'இருமல்', 'வயிறு', 'வலி', 'நோய்', 'மருத்துவர்',
                'மருந்து', 'உதவி', 'வணக்கம்', 'நன்றி', 'இல்', 'கு', 'தான்'
            ],
            'gu': [
                'તાવ', 'માથાનો દુખાવો', 'ખાંસી', 'પેટ', 'દુખાવો', 'બીમાર', 'ડૉક્ટર',
                'દવા', 'મદદ', 'નમસ્તે', 'આભાર', 'છે', 'માં', 'ને'
            ],
            'mr': [
                'ताप', 'डोकेदुखी', 'खोकला', 'पोट', 'दुखणे', 'आजारी', 'डॉक्टर',
                'औषध', 'मदत', 'नमस्कार', 'धन्यवाद', 'आहे', 'मध्ये', 'ला'
            ],
            'kn': [
                'ಜ್ವರ', 'ತಲೆನೋವು', 'ಕೆಮ್ಮು', 'ಹೊಟ್ಟೆ', 'ನೋವು', 'ಅನಾರೋಗ್ಯ', 'ವೈದ್ಯ',
                'ಔಷಧ', 'ಸಹಾಯ', 'ನಮಸ್ಕಾರ', 'ಧನ್ಯವಾದ', 'ಇದೆ', 'ಲ್ಲಿ', 'ಗೆ'
            ]
        }
        
        # Common phrases for each language
        self.common_phrases = {
            'greeting': {
                'en': 'Hello! How can I help you with your health today?',
                'hi': 'नमस्ते! आज मैं आपके स्वास्थ्य में कैसे मदद कर सकता हूं?',
                'bn': 'নমস্কার! আজ আমি কীভাবে আপনার স্বাস্থ্যের জন্য সাহায্য করতে পারি?',
                'te': 'నమస్కారం! నేను మీ ఆరోగ్యంలో ఎలా సహాయం చేయగలను?',
                'ta': 'வணக்கம்! இன்று உங்கள் உடல்நலத்தில் நான் எப்படி உதவ முடியும்?',
                'gu': 'નમસ્તે! આજે હું તમારી તબિયતમાં કેવી રીતે મદદ કરી શકું?',
                'mr': 'नमस्कार! आज मी तुमच्या आरोग्यात कशी मदत करू शकतो?',
                'kn': 'ನಮಸ್ಕಾರ! ಇಂದು ನಾನು ನಿಮ್ಮ ಆರೋಗ್ಯದಲ್ಲಿ ಹೇಗೆ ಸಹಾಯ ಮಾಡಬಹುದು?'
            },
            'symptom_inquiry': {
                'en': 'Can you describe your symptoms in detail?',
                'hi': 'क्या आप अपने लक्षणों का विस्तार से वर्णन कर सकते हैं?',
                'bn': 'আপনি কি আপনার লক্ষণগুলি বিস্তারিতভাবে বর্ণনা করতে পারেন?',
                'te': 'మీరు మీ లక్షణాలను వివరంగా చెప్పగలరా?',
                'ta': 'உங்கள் அறிகுறிகளை விரிவாக விவரிக்க முடியுமா?',
                'gu': 'શું તમે તમારા લક્ષણોનું વિગતવાર વર્ણન કરી શકો છો?',
                'mr': 'तुम्ही तुमच्या लक्षणांचे तपशीलवार वर्णन करू शकता का?',
                'kn': 'ನಿಮ್ಮ ಲಕ್ಷಣಗಳನ್ನು ವಿಸ್ತಾರವಾಗಿ ವಿವರಿಸಬಹುದೇ?'
            },
            'emergency_message': {
                'en': '🚨 This seems urgent! Please contact emergency services: 108',
                'hi': '🚨 यह जरूरी लगता है! कृपया आपातकालीन सेवाओं से संपर्क करें: 108',
                'bn': '🚨 এটি জরুরি মনে হচ্ছে! অনুগ্রহ করে জরুরি সেবায় যোগাযোগ করুন: ১০৮',
                'te': '🚨 ఇది అత్యవసరంగా అనిపిస్తుంది! దయచేసి అత్యవసర సేవలను సంప్রదించండి: 108',
                'ta': '🚨 இது அவசரமாகத் தோன்றுகிறது! அவசர சேவைகளைத் தொடர்பு கொள்ளுங்கள்: 108',
                'gu': '🚨 આ તાત્કાલિક લાગે છે! કૃપા કરીને કટોકટીની સેવાઓનો સંપર્ક કરો: 108',
                'mr': '🚨 हे तातडीचे वाटते! कृपया आणीबाणी सेवांशी संपर्क साधा: 108',
                'kn': '🚨 ಇದು ತುರ್ತಾಗಿ ತೋರುತ್ತಿದೆ! ದಯವಿಟ್ಟು ತುರ್ತು ಸೇವೆಗಳನ್ನು ಸಂಪರ್ಕಿಸಿ: 108'
            },
            'thank_you': {
                'en': 'Thank you! Take care of your health.',
                'hi': 'धन्यवाद! अपने स्वास्थ्य का ख्याल रखें।',
                'bn': 'ধন্যবাদ! আপনার স্বাস্থ্যের যত্ন নিন।',
                'te': 'ధన్యవాదాలు! మీ ఆరోగ్యాన్ని జాగ్రత్తగా చూసుకోండి।',
                'ta': 'நன்றி! உங்கள் உடல்நலத்தை கவனித்துக்கொள்ளுங்கள்।',
                'gu': 'આભાર! તમારી તબિયતનું ધ્યાન રાખો।',
                'mr': 'धन्यवाद! तुमच्या आरोग्याची काळजी घ्या।',
                'kn': 'ಧನ್ಯವಾದಗಳು! ನಿಮ್ಮ ಆರೋಗ್ಯವನ್ನು ನೋಡಿಕೊಳ್ಳಿ।'
            }
        }
    
    def detect_language(self, text):
        """Detect language from input text"""
        try:
            if not text or not text.strip():
                return 'en'
            
            text_lower = text.lower()
            
            # Count matches for each language
            language_scores = {}
            
            for lang, patterns in self.language_patterns.items():
                score = 0
                for pattern in patterns:
                    if pattern in text_lower:
                        score += 1
                
                # Weight by pattern frequency
                if score > 0:
                    language_scores[lang] = score / len(patterns)
            
            # If no patterns matched, check character scripts
            if not language_scores:
                return self.detect_by_script(text)
            
            # Return language with highest score
            detected_lang = max(language_scores, key=language_scores.get)
            
            # Confidence threshold
            if language_scores[detected_lang] < 0.1:
                return 'en'  # Default to English if confidence is low
            
            logger.info(f"Detected language: {detected_lang} with score: {language_scores[detected_lang]}")
            return detected_lang
            
        except Exception as e:
            logger.error(f"Error in language detection: {str(e)}")
            return 'en'  # Default to English on error
    
    def detect_by_script(self, text):
        """Detect language by character script"""
        try:
            # Count characters in different scripts
            devanagari_count = sum(1 for char in text if '\u0900' <= char <= '\u097F')
            bengali_count = sum(1 for char in text if '\u0980' <= char <= '\u09FF')
            telugu_count = sum(1 for char in text if '\u0C00' <= char <= '\u0C7F')
            tamil_count = sum(1 for char in text if '\u0B80' <= char <= '\u0BFF')
            kannada_count = sum(1 for char in text if '\u0C80' <= char <= '\u0CFF')
            gujarati_count = sum(1 for char in text if '\u0A80' <= char <= '\u0AFF')
            
            total_chars = len([char for char in text if char.isalpha()])
            
            if total_chars == 0:
                return 'en'
            
            # Calculate proportions
            if devanagari_count / total_chars > 0.3:
                return 'hi'  # Could also be Marathi, but Hindi is more common
            elif bengali_count / total_chars > 0.3:
                return 'bn'
            elif telugu_count / total_chars > 0.3:
                return 'te'
            elif tamil_count / total_chars > 0.3:
                return 'ta'
            elif kannada_count / total_chars > 0.3:
                return 'kn'
            elif gujarati_count / total_chars > 0.3:
                return 'gu'
            else:
                return 'en'
                
        except Exception as e:
            logger.error(f"Error in script detection: {str(e)}")
            return 'en'
    
    def get_phrase(self, phrase_key, language='en'):
        """Get localized phrase"""
        try:
            phrases = self.common_phrases.get(phrase_key, {})
            return phrases.get(language, phrases.get('en', ''))
        except Exception as e:
            logger.error(f"Error getting phrase: {str(e)}")
            return ''
    
    def is_supported_language(self, language_code):
        """Check if language is supported"""
        return language_code in self.supported_languages
    
    def get_language_name(self, language_code):
        """Get human-readable language name"""
        return self.supported_languages.get(language_code, 'Unknown')
    
    def get_supported_languages_list(self):
        """Get list of supported languages"""
        return list(self.supported_languages.keys())
    
    def translate_medical_terms(self, term, from_lang, to_lang):
        """Translate common medical terms between languages"""
        medical_translations = {
            'fever': {
                'en': 'fever',
                'hi': 'बुखार',
                'bn': 'জ্বর',
                'te': 'జ్వరం',
                'ta': 'காய்ச்சல்',
                'gu': 'તાવ',
                'mr': 'ताप',
                'kn': 'ಜ್ವರ'
            },
            'cough': {
                'en': 'cough',
                'hi': 'खांसी',
                'bn': 'কাশি',
                'te': 'దగ్గు',
                'ta': 'இருமல்',
                'gu': 'ખાંસી',
                'mr': 'खोकला',
                'kn': 'ಕೆಮ್ಮು'
            },
            'headache': {
                'en': 'headache',
                'hi': 'सिरदर्द',
                'bn': 'মাথাব্যথা',
                'te': 'తలనొప్పి',
                'ta': 'தலைவலி',
                'gu': 'માથાનો દુખાવો',
                'mr': 'डोकेदुखी',
                'kn': 'ತಲೆನೋವು'
            },
            'stomach_pain': {
                'en': 'stomach pain',
                'hi': 'पेट दर्द',
                'bn': 'পেট ব্যথা',
                'te': 'కడుపు నొప్పి',
                'ta': 'வயிற்று வலி',
                'gu': 'પેટ દુખાવો',
                'mr': 'पोटदुखी',
                'kn': 'ಹೊಟ್ಟೆ ನೋವು'
            },
            'doctor': {
                'en': 'doctor',
                'hi': 'डॉक्टर',
                'bn': 'ডাক্তার',
                'te': 'వైద్యుడు',
                'ta': 'மருத்துவர்',
                'gu': 'ડૉક્ટર',
                'mr': 'डॉक्टर',
                'kn': 'ವೈದ್ಯ'
            },
            'medicine': {
                'en': 'medicine',
                'hi': 'दवा',
                'bn': 'ওষুধ',
                'te': 'మందు',
                'ta': 'மருந்து',
                'gu': 'દવા',
                'mr': 'औषध',
                'kn': 'ಔಷಧ'
            }
        }
        
        try:
            term_lower = term.lower()
            for key, translations in medical_translations.items():
                if term_lower in translations.get(from_lang, '').lower():
                    return translations.get(to_lang, term)
            return term
        except Exception as e:
            logger.error(f"Error translating medical term: {str(e)}")
            return term