# whatsapp_bot.py - WhatsApp Integration
import re
from datetime import datetime
import logging

logger = logging.getLogger(__name__)

class WhatsAppBot:
    def __init__(self):
        self.user_sessions = {}  # Store user conversation state
        
    def process_message(self, message, phone_number, symptom_checker, language_manager, vaccination_data, emergency_contacts):
        """Process incoming WhatsApp message"""
        try:
            # Clean the message
            message = message.strip()
            
            # Detect language
            detected_language = language_manager.detect_language(message)
            
            # Handle different types of messages
            if self.is_greeting(message):
                return self.get_welcome_message(detected_language)
            
            elif self.is_help_request(message):
                return self.get_help_message(detected_language)
            
            elif self.is_emergency(message, detected_language):
                return emergency_contacts.get_emergency_response(detected_language)
            
            elif self.is_vaccination_query(message):
                return self.handle_vaccination_query(message, detected_language, vaccination_data)
            
            elif self.is_symptom_query(message):
                return symptom_checker.analyze_symptoms(message, detected_language)
            
            else:
                # General health query
                return symptom_checker.analyze_symptoms(message, detected_language)
                
        except Exception as e:
            logger.error(f"Error in WhatsApp message processing: {str(e)}")
            return "Sorry, I encountered an error. Please try again."
    
    def is_greeting(self, message):
        """Check if message is a greeting"""
        greetings = ['hi', 'hello', 'hey', 'namaste', 'नमस्ते', 'हैलो', 'start', 'begin']
        return any(greeting in message.lower() for greeting in greetings)
    
    def is_help_request(self, message):
        """Check if user is asking for help/menu"""
        help_keywords = ['help', 'menu', 'options', 'commands', 'मदद', 'सहायता', 'मेनू']
        return any(keyword in message.lower() for keyword in help_keywords)
    
    def is_emergency(self, message, language):
        """Check if this is an emergency situation"""
        emergency_keywords = {
            'en': ['emergency', 'urgent', 'severe pain', 'can\'t breathe', 'unconscious', 'bleeding heavily', 'heart attack', 'stroke'],
            'hi': ['आपातकाल', 'तत्काल', 'तेज दर्द', 'सांस नहीं', 'बेहोश', 'खून बह रहा', 'दिल का दौरा']
        }
        
        keywords = emergency_keywords.get(language, emergency_keywords['en'])
        return any(keyword in message.lower() for keyword in keywords)
    
    def is_vaccination_query(self, message):
        """Check if message is about vaccination"""
        vax_keywords = ['vaccine', 'vaccination', 'immunization', 'shot', 'टीका', 'टीकाकरण', 'वैक्सीन']
        return any(keyword in message.lower() for keyword in vax_keywords)
    
    def is_symptom_query(self, message):
        """Check if message describes symptoms"""
        symptom_keywords = ['fever', 'cough', 'pain', 'headache', 'sick', 'ill', 'बुखार', 'खांसी', 'दर्द', 'सिरदर्द', 'बीमार']
        return any(keyword in message.lower() for keyword in symptom_keywords)
    
    def get_welcome_message(self, language):
        """Generate welcome message"""
        welcome_messages = {
            'en': """🏥 **Welcome to AI Health Assistant!**

I can help you with:
• 🩺 Symptom checking & health advice
• 💉 Vaccination schedules
• 🚨 Emergency contacts
• 💊 Basic treatment guidance (Ayurvedic & Allopathic)

*Type your health question or send 'HELP' for more options.*

⚠️ *Note: This is not a substitute for professional medical care. For emergencies, call 108.*""",

            'hi': """🏥 **AI स्वास्थ्य सहायक में आपका स्वागत है!**

मैं आपकी मदद कर सकता हूं:
• 🩺 लक्षण जांच और स्वास्थ्य सलाह
• 💉 टीकाकरण कार्यक्रम
• 🚨 आपातकालीन संपर्क
• 💊 बुनियादी उपचार मार्गदर्शन (आयुर्वेदिक और एलोपैथिक)

*अपना स्वास्थ्य प्रश्न लिखें या अधिक विकल्पों के लिए 'HELP' भेजें।*

⚠️ *नोट: यह पेशेवर चिकित्सा देखभाल का विकल्प नहीं है। आपातकाल के लिए 108 कॉल करें।*"""
        }
        
        return welcome_messages.get(language, welcome_messages['en'])
    
    def get_help_message(self, language):
        """Generate help message"""
        help_messages = {
            'en': """🔍 **How to use Health Assistant:**

**For Symptoms:**
• "I have fever and cough"
• "My child has stomach pain"
• "Headache for 2 days"

**For Vaccination:**
• "Vaccine for 6 month baby"
• "When is next vaccination due?"

**For Emergencies:**
• "Emergency" or "Urgent help needed"

**Commands:**
• HELP - Show this menu
• EMERGENCY - Get emergency contacts
• VACCINE - Vaccination information

*Just describe your health concern in simple words!*""",

            'hi': """🔍 **स्वास्थ्य सहायक का उपयोग कैसे करें:**

**लक्षणों के लिए:**
• "मुझे बुखार और खांसी है"
• "मेरे बच्चे के पेट में दर्द है"
• "2 दिन से सिरदर्द है"

**टीकाकरण के लिए:**
• "6 महीने के बच्चे के लिए टीका"
• "अगला टीकाकरण कब है?"

**आपातकाल के लिए:**
• "आपातकाल" या "तत्काल मदद चाहिए"

**कमांड:**
• HELP - यह मेनू दिखाएं
• EMERGENCY - आपातकालीन संपर्क
• VACCINE - टीकाकरण जानकारी

*बस सरल शब्दों में अपनी स्वास्थ्य समस्या बताएं!*"""
        }
        
        return help_messages.get(language, help_messages['en'])
    
    def handle_vaccination_query(self, message, language, vaccination_data):
        """Handle vaccination-related queries"""
        try:
            # Extract age if mentioned
            age_match = re.search(r'(\d+)\s*(month|months|year|years|महीने|साल)', message.lower())
            if age_match:
                age_value = int(age_match.group(1))
                age_unit = age_match.group(2)
                
                # Convert to months
                age_months = age_value if 'month' in age_unit or 'महीने' in age_unit else age_value * 12
                
                return vaccination_data.get_vaccination_schedule(age_months, language)
            else:
                # General vaccination info
                return vaccination_data.get_general_vaccination_info(language)
                
        except Exception as e:
            logger.error(f"Error handling vaccination query: {str(e)}")
            return "Sorry, I couldn't process your vaccination query. Please try again."