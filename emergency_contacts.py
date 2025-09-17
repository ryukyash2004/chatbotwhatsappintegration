# emergency_contacts.py - Enhanced Emergency Response System
import logging
from datetime import datetime
import json

logger = logging.getLogger(__name__)

class EmergencyContacts:
    def __init__(self):
        self.emergency_database = self.load_emergency_database()
        self.emergency_keywords = self.load_emergency_keywords()
    
    def load_emergency_database(self):
        """Load comprehensive emergency contacts database"""
        return {
            'national': {
                'ambulance': {
                    'number': '108',
                    'name': {'en': 'National Ambulance Service', 'hi': 'राष्ट्रीय एम्बुलेंस सेवा'},
                    'available': '24/7',
                    'free': True
                },
                'health_helpline': {
                    'number': '1075',
                    'name': {'en': 'Health Helpline', 'hi': 'स्वास्थ्य हेल्पलाइन'},
                    'available': '24/7',
                    'free': True
                },
                'disaster_management': {
                    'number': '1070',
                    'name': {'en': 'Disaster Management', 'hi': 'आपदा प्रबंधन'},
                    'available': '24/7',
                    'free': True
                },
                'police': {
                    'number': '100',
                    'name': {'en': 'Police Emergency', 'hi': 'पुलिस आपातकाल'},
                    'available': '24/7',
                    'free': True
                },
                'fire': {
                    'number': '101',
                    'name': {'en': 'Fire Emergency', 'hi': 'अग्निशमन सेवा'},
                    'available': '24/7',
                    'free': True
                },
                'women_helpline': {
                    'number': '1091',
                    'name': {'en': 'Women Helpline', 'hi': 'महिला हेल्पलाइन'},
                    'available': '24/7',
                    'free': True
                },
                'child_helpline': {
                    'number': '1098',
                    'name': {'en': 'Child Helpline', 'hi': 'बाल हेल्पलाइन'},
                    'available': '24/7',
                    'free': True
                }
            },
            'regional': {
                'maharashtra': {
                    'health_department': '022-22026428',
                    'poison_control': '1066',
                    'blood_bank': '1910'
                },
                'karnataka': {
                    'health_department': '080-22961350',
                    'arogya_sahayavani': '14410'
                },
                'tamil_nadu': {
                    'health_department': '044-25210801',
                    'emergency_ambulance': '108'
                },
                'uttar_pradesh': {
                    'health_department': '0522-2715546',
                    'jan_aushadhi': '1800-111-565'
                },
                'madhya_pradesh': {
                    'health_department': '0755-2527264',
                    'spandan_ambulance': '108'
                }
            },
            'specialized': {
                'poison_control': {
                    'number': '1066',
                    'name': {'en': 'National Poison Information Centre', 'hi': 'राष्ट्रीय विष सूचना केंद्र'},
                    'location': 'AIIMS, New Delhi'
                },
                'mental_health': {
                    'number': '9152987821',
                    'name': {'en': 'COOJ Mental Health Foundation', 'hi': 'कूज मानसिक स्वास्थ्य फाउंडेशन'},
                    'timings': '9 AM - 6 PM'
                },
                'suicide_prevention': {
                    'number': '9152987821',
                    'name': {'en': 'Suicide Prevention Helpline', 'hi': 'आत्महत्या रोकथाम हेल्पलाइन'},
                    'available': '24/7'
                },
                'covid_helpline': {
                    'number': '1075',
                    'name': {'en': 'COVID-19 Helpline', 'hi': 'कोविड-19 हेल्पलाइन'},
                    'available': '24/7'
                }
            }
        }
    
    def load_emergency_keywords(self):
        """Load emergency detection keywords"""
        return {
            'critical_emergency': {
                'en': ['chest pain', 'heart attack', 'stroke', 'unconscious', 'not breathing', 
                       'severe bleeding', 'choking', 'overdose', 'poisoning', 'severe head injury'],
                'hi': ['सीने में दर्द', 'दिल का दौरा', 'लकवा', 'बेहोश', 'सांस नहीं', 
                       'तेज खून बहना', 'गला घुटना', 'जहर', 'सिर की गंभीर चोट']
            },
            'urgent': {
                'en': ['severe pain', 'high fever', 'difficulty breathing', 'vomiting blood',
                       'severe allergic reaction', 'broken bone', 'deep cut'],
                'hi': ['तेज दर्द', 'तेज बुखार', 'सांस लेने में तकलीफ', 'खून की उल्टी',
                       'गंभीर एलर्जी', 'हड्डी टूटना', 'गहरा कटना']
            },
            'moderate': {
                'en': ['fever', 'cough', 'headache', 'stomach pain', 'diarrhea', 'rash'],
                'hi': ['बुखार', 'खांसी', 'सिरदर्द', 'पेट दर्द', 'दस्त', 'दाने']
            }
        }
    
    def detect_emergency_level(self, message, language='en'):
        """Detect emergency level from message"""
        try:
            message_lower = message.lower()
            
            # Check for critical emergency keywords
            critical_keywords = self.emergency_keywords['critical_emergency'].get(language, [])
            if any(keyword in message_lower for keyword in critical_keywords):
                return 'critical'
            
            # Check for urgent keywords
            urgent_keywords = self.emergency_keywords['urgent'].get(language, [])
            if any(keyword in message_lower for keyword in urgent_keywords):
                return 'urgent'
            
            # Check for moderate keywords
            moderate_keywords = self.emergency_keywords['moderate'].get(language, [])
            if any(keyword in message_lower for keyword in moderate_keywords):
                return 'moderate'
            
            return 'non_emergency'
            
        except Exception as e:
            logger.error(f"Error detecting emergency level: {str(e)}")
            return 'urgent'  # Default to urgent for safety
    
    def get_emergency_response(self, message=None, language='en', region=None):
        """Get appropriate emergency response based on message"""
        try:
            if message:
                emergency_level = self.detect_emergency_level(message, language)
            else:
                emergency_level = 'critical'  # Default to critical if no message
            
            if emergency_level == 'critical':
                return self.get_critical_emergency_response(language)
            elif emergency_level == 'urgent':
                return self.get_urgent_response(language)
            else:
                return self.get_general_emergency_contacts(language, region)
                
        except Exception as e:
            logger.error(f"Error getting emergency response: {str(e)}")
            return self.get_critical_emergency_response(language)
    
    def get_critical_emergency_response(self, language='en'):
        """Get critical emergency response"""
        if language == 'hi':
            return """🚨 **आपातकाल - तुरंत कार्रवाई करें!**

**अभी करें:**
📞 **108** - एम्बुलेंस (फ्री कॉल)
📞 **100** - पुलिस (यदि जरूरत हो)
📞 **101** - अग्निशमन (आग/गैस लीक)

**तत्काल निर्देश:**
• मरीज को हिलाएं नहीं
• सांस की जांच करें
• CPR दें यदि आप जानते हैं
• मरीज के साथ रहें

**महत्वपूर्ण:**
⏰ समय बर्बाद न करें
🏥 निकटतम अस्पताल जाने को तैयार रहें
💊 मरीज की दवाइयां साथ लें

**यह AI सलाह है - तुरंत मेडिकल हेल्प लें!**"""
        else:
            return """🚨 **CRITICAL EMERGENCY - ACT NOW!**

**Call Immediately:**
📞 **108** - Ambulance (Free call)
📞 **100** - Police (if needed)
📞 **101** - Fire (fire/gas leak)

**Immediate Instructions:**
• Don't move the patient
• Check breathing
• Give CPR if you know how
• Stay with patient

**Important:**
⏰ Don't waste time
🏥 Be ready to go to nearest hospital
💊 Take patient's medications

**This is AI advice - GET MEDICAL HELP NOW!**"""
    
    def get_urgent_response(self, language='en'):
        """Get urgent response"""
        if language == 'hi':
            return """⚠️ **तत्काल चिकित्सा सहायता चाहिए**

**प्राथमिकता कॉल:**
📞 **108** - एम्बुलेंस
📞 **1075** - स्वास्थ्य हेल्पलाइन

**अभी करें:**
• लक्षणों को नोट करें
• मरीज़ को शांत रखें
• पानी पिलाएं (यदि होश में है)
• अस्पताल जाने को तैयार रहें

**निकटतम सुविधाएं:**
• सरकारी अस्पताल - 108 से पूछें
• प्राइवेट क्लिनिक - Google Maps देखें
• दवा की दुकान - 24/7 खुली

**गंभीर हो तो 108 कॉल करें!**"""
        else:
            return """⚠️ **URGENT MEDICAL ATTENTION NEEDED**

**Priority Calls:**
📞 **108** - Ambulance
📞 **1075** - Health Helpline

**Do Now:**
• Note down symptoms
• Keep patient calm
• Give water (if conscious)
• Prepare for hospital visit

**Nearest Facilities:**
• Government Hospital - Ask 108
• Private Clinic - Check Google Maps
• Pharmacy - 24/7 available

**If serious, call 108 immediately!**"""
    
    def get_general_emergency_contacts(self, language='en', region=None):
        """Get general emergency contacts"""
        try:
            response_parts = []
            
            # Header
            if language == 'hi':
                response_parts.append("📞 **आपातकालीन संपर्क सूची**\n")
                response_parts.append("**राष्ट्रीय हेल्पलाइन:**")
            else:
                response_parts.append("📞 **Emergency Contact Directory**\n")
                response_parts.append("**National Helplines:**")
            
            # National emergency numbers
            national_contacts = self.emergency_database['national']
            for service, details in national_contacts.items():
                name = details['name'][language]
                response_parts.append(f"• {name}: **{details['number']}**")
            
            response_parts.append("")
            
            # Regional contacts if specified
            if region and region in self.emergency_database['regional']:
                regional_contacts = self.emergency_database['regional'][region]
                if language == 'hi':
                    response_parts.append("**राज्य स्वास्थ्य विभाग:**")
                else:
                    response_parts.append("**State Health Department:**")
                
                for service, number in regional_contacts.items():
                    response_parts.append(f"• {service.replace('_', ' ').title()}: **{number}**")
                response_parts.append("")
            
            # Specialized services
            if language == 'hi':
                response_parts.append("**विशेष सेवाएं:**")
            else:
                response_parts.append("**Specialized Services:**")
            
            specialized = self.emergency_database['specialized']
            for service, details in specialized.items():
                name = details['name'][language]
                response_parts.append(f"• {name}: **{details['number']}**")
            
            # Footer
            response_parts.append("")
            if language == 'hi':
                response_parts.append("⚠️ **याद रखें:** गंभीर स्थिति में तुरंत 108 डायल करें")
                response_parts.append("🏥 सभी सेवाएं मुफ्त हैं")
            else:
                response_parts.append("⚠️ **Remember:** For serious situations, dial 108 immediately")
                response_parts.append("🏥 All services are free of cost")
            
            return "\n".join(response_parts)
            
        except Exception as e:
            logger.error(f"Error getting emergency contacts: {str(e)}")
            return self.get_basic_emergency_response(language)
    
    def get_contacts(self, region='general', language='en'):
        """Get emergency contacts for API endpoint"""
        return self.get_general_emergency_contacts(language, region)
    
    def get_sms_emergency_contacts(self):
        """Get abbreviated emergency contacts for SMS"""
        return """EMERGENCY CONTACTS:
108 - Ambulance (FREE)
100 - Police
101 - Fire
1075 - Health Helpline
1091 - Women Help
1098 - Child Help
Save these numbers!"""
    
    def get_basic_emergency_response(self, language='en'):
        """Get basic emergency response for errors"""
        if language == 'hi':
            return """🚨 **आपातकाल:**
📞 108 - एम्बुलेंस
📞 100 - पुलिस  
📞 101 - अग्निशमन
तुरंत कॉल करें!"""
        else:
            return """🚨 **EMERGENCY:**
📞 108 - Ambulance
📞 100 - Police
📞 101 - Fire
Call immediately!"""