# symptom_checker.py - Rule-based Symptom Analysis
import re
from datetime import datetime
import logging

logger = logging.getLogger(__name__)

class SymptomChecker:
    def __init__(self):
        self.symptom_database = self.load_symptom_database()
        self.emergency_symptoms = self.load_emergency_symptoms()
        
    def load_symptom_database(self):
        """Load rule-based symptom knowledge base"""
        return {
            'fever': {
                'en': {
                    'description': 'Body temperature above normal (98.6°F/37°C)',
                    'advice': '• Take paracetamol 500mg every 6-8 hours\n• Drink plenty of fluids\n• Rest in cool environment\n• Use cool compress on forehead',
                    'ayurvedic': '• Drink tulsi (basil) tea\n• Take ginger with honey\n• Apply sandalwood paste on forehead',
                    'when_to_see_doctor': 'If fever >103°F (39.4°C) or lasts >3 days',
                    'warning_signs': ['difficulty breathing', 'severe headache', 'stiff neck', 'confusion']
                },
                'hi': {
                    'description': 'शरीर का तापमान सामान्य से अधिक (98.6°F/37°C)',
                    'advice': '• पैरासिटामोल 500mg हर 6-8 घंटे में लें\n• खूब पानी पिएं\n• ठंडी जगह पर आराम करें\n• माथे पर ठंडा कपड़ा रखें',
                    'ayurvedic': '• तुलसी की चाय पिएं\n• अदरक शहद के साथ लें\n• माथे पर चंदन का लेप लगाएं',
                    'when_to_see_doctor': '103°F (39.4°C) से अधिक बुखार या 3 दिन से अधिक रहने पर',
                    'warning_signs': ['सांस लेने में तकलीफ', 'तेज सिरदर्द', 'गर्दन में अकड़न', 'बेहोशी']
                }
            },
            'cough': {
                'en': {
                    'description': 'Forceful expulsion of air from lungs',
                    'advice': '• Stay hydrated\n• Use throat lozenges\n• Steam inhalation 2-3 times daily\n• Avoid cold drinks',
                    'ayurvedic': '• Mix honey with warm water\n• Drink ginger tea\n• Chew tulsi leaves\n• Gargle with salt water',
                    'when_to_see_doctor': 'If cough lasts >2 weeks or has blood',
                    'warning_signs': ['coughing blood', 'severe chest pain', 'difficulty breathing']
                },
                'hi': {
                    'description': 'फेफड़ों से हवा का जोर से निकलना',
                    'advice': '• पानी पीते रहें\n• गले की गोली लें\n• दिन में 2-3 बार भाप लें\n• ठंडे पेय से बचें',
                    'ayurvedic': '• गर्म पानी में शहद मिलाकर पिएं\n• अदरक की चाय पिएं\n• तुलसी के पत्ते चबाएं\n• नमक के पानी से गरारा करें',
                    'when_to_see_doctor': '2 हफ्ते से अधिक खांसी या खून आने पर',
                    'warning_signs': ['खांसी में खून', 'सीने में तेज दर्द', 'सांस लेने में तकलीफ']
                }
            },
            'headache': {
                'en': {
                    'description': 'Pain in head or upper neck',
                    'advice': '• Rest in dark, quiet room\n• Apply cold or warm compress\n• Stay hydrated\n• Take paracetamol if needed',
                    'ayurvedic': '• Apply peppermint oil to temples\n• Drink ajwain (carom seed) water\n• Practice deep breathing\n• Massage with sesame oil',
                    'when_to_see_doctor': 'If severe, sudden onset, or with fever',
                    'warning_signs': ['sudden severe headache', 'stiff neck', 'vision changes', 'confusion']
                },
                'hi': {
                    'description': 'सिर या गर्दन के ऊपरी हिस्से में दर्द',
                    'advice': '• अंधेरे, शांत कमरे में आराम करें\n• ठंडी या गर्म पट्टी लगाएं\n• पानी पीते रहें\n• जरूरत पड़े तो पैरासिटामोल लें',
                    'ayurvedic': '• कनपटी पर पुदीना का तेल लगाएं\n• अजवाइन का पानी पिएं\n• गहरी सांस लें\n• तिल के तेल से मालिश करें',
                    'when_to_see_doctor': 'तेज, अचानक सिरदर्द या बुखार के साथ हो तो',
                    'warning_signs': ['अचानक तेज सिरदर्द', 'गर्दन में अकड़न', 'देखने में समस्या', 'बेहोशी']
                }
            },
            'stomach_pain': {
                'en': {
                    'description': 'Discomfort in abdominal area',
                    'advice': '• Drink warm water\n• Avoid solid foods temporarily\n• Try BRAT diet (banana, rice, applesauce, toast)\n• Rest',
                    'ayurvedic': '• Drink ginger tea\n• Take ajwain with warm water\n• Apply warm compress on stomach\n• Drink mint tea',
                    'when_to_see_doctor': 'If severe pain, vomiting, or fever',
                    'warning_signs': ['severe sharp pain', 'blood in vomit', 'high fever', 'rigid abdomen']
                },
                'hi': {
                    'description': 'पेट के क्षेत्र में परेशानी',
                    'advice': '• गर्म पानी पिएं\n• ठोस खाना कुछ समय के लिए बंद करें\n• केला, चावल, टोस्ट लें\n• आराम करें',
                    'ayurvedic': '• अदरक की चाय पिएं\n• गर्म पानी के साथ अजवाइन लें\n• पेट पर गर्म सेक करें\n• पुदीना की चाय पिएं',
                    'when_to_see_doctor': 'तेज दर्द, उल्टी या बुखार होने पर',
                    'warning_signs': ['तेज चुभने वाला दर्द', 'उल्टी में खून', 'तेज बुखार', 'सख्त पेट']
                }
            }
        }
    
    def load_emergency_symptoms(self):
        """Load emergency symptom patterns"""
        return {
            'en': [
                'chest pain', 'heart attack', 'can\'t breathe', 'difficulty breathing',
                'unconscious', 'bleeding heavily', 'severe head injury', 'stroke',
                'poisoning', 'overdose', 'choking', 'severe allergic reaction'
            ],
            'hi': [
                'सीने में दर्द', 'दिल का दौरा', 'सांस नहीं आ रही', 'सांस लेने में तकलीफ',
                'बेहोश', 'खून बह रहा', 'सिर में चोट', 'लकवा',
                'जहर', 'दवा की अधिकता', 'गला घुट रहा', 'एलर्जी'
            ]
        }
    
    def analyze_symptoms(self, message, language='en'):
        """Analyze symptoms and provide advice"""
        try:
            message_lower = message.lower()
            
            # Check for emergency first
            if self.is_emergency_case(message, language):
                return self.get_emergency_response(language)
            
            # Find matching symptoms
            detected_symptoms = self.detect_symptoms(message_lower, language)
            
            if not detected_symptoms:
                return self.get_general_health_advice(language)
            
            # Generate response for detected symptoms
            response = self.generate_symptom_response(detected_symptoms, language)
            return response
            
        except Exception as e:
            logger.error(f"Error in symptom analysis: {str(e)}")
            return self.get_error_response(language)
    
    def is_emergency_case(self, message, language):
        """Check if this is an emergency case"""
        emergency_keywords = self.emergency_symptoms.get(language, self.emergency_symptoms['en'])
        return any(keyword in message.lower() for keyword in emergency_keywords)
    
    def detect_symptoms(self, message, language):
        """Detect symptoms mentioned in the message"""
        detected = []
        
        for symptom, data in self.symptom_database.items():
            # Check for English symptom names
            if symptom in message:
                detected.append(symptom)
            
            # Check for Hindi symptom names (basic mapping)
            hindi_mapping = {
                'fever': ['बुखार', 'ताप'],
                'cough': ['खांसी', 'खंखार'],
                'headache': ['सिरदर्द', 'सिर दर्द'],
                'stomach_pain': ['पेट दर्द', 'पेट में दर्द']
            }
            
            if symptom in hindi_mapping:
                for hindi_term in hindi_mapping[symptom]:
                    if hindi_term in message:
                        detected.append(symptom)
                        break
        
        return list(set(detected))  # Remove duplicates
    
    def generate_symptom_response(self, symptoms, language):
        """Generate comprehensive response for symptoms"""
        try:
            response_parts = []
            
            # Header
            if language == 'hi':
                response_parts.append("🩺 **स्वास्थ्य सलाह:**\n")
            else:
                response_parts.append("🩺 **Health Advice:**\n")
            
            # Process each symptom
            for symptom in symptoms[:2]:  # Limit to 2 symptoms for clarity
                symptom_data = self.symptom_database[symptom][language]
                
                if language == 'hi':
                    response_parts.append(f"**{symptom} (लक्षण):**")
                else:
                    response_parts.append(f"**{symptom.title()}:**")
                
                response_parts.append(f"• {symptom_data['description']}\n")
                
                response_parts.append("**💊 एलोपैथिक उपचार:**" if language == 'hi' else "**💊 Allopathic Treatment:**")
                response_parts.append(symptom_data['advice'])
                
                response_parts.append("**🌿 आयुर्वेदिक उपचार:**" if language == 'hi' else "**🌿 Ayurvedic Treatment:**")
                response_parts.append(symptom_data['ayurvedic'])
                
                # Warning signs
                if symptom_data.get('warning_signs'):
                    response_parts.append("**⚠️ चेतावनी संकेत:**" if language == 'hi' else "**⚠️ Warning Signs:**")
                    warning_signs = ", ".join(symptom_data['warning_signs'])
                    response_parts.append(f"• {warning_signs}")
                
                response_parts.append("**🏥 डॉक्टर से कब मिलें:**" if language == 'hi' else "**🏥 When to See Doctor:**")
                response_parts.append(f"• {symptom_data['when_to_see_doctor']}\n")
            
            # Footer
            if language == 'hi':
                response_parts.append("⚠️ **महत्वपूर्ण:** यह सलाह केवल मार्गदर्शन के लिए है। गंभीर स्थिति में तुरंत डॉक्टर से मिलें।")
                response_parts.append("\n📞 आपातकाल: 108 (एम्बुलेंस), 102 (स्वास्थ्य हेल्पलाइन)")
            else:
                response_parts.append("⚠️ **Important:** This advice is for guidance only. Consult a doctor immediately for serious conditions.")
                response_parts.append("\n📞 Emergency: 108 (Ambulance), 102 (Health Helpline)")
            
            return "\n".join(response_parts)
            
        except Exception as e:
            logger.error(f"Error generating symptom response: {str(e)}")
            return self.get_error_response(language)
    
    def get_emergency_response(self, language):
        """Generate emergency response"""
        if language == 'hi':
            return """🚨 **आपातकाल - तुरंत कार्रवाई करें!**

**तत्काल करें:**
• 108 पर कॉल करें (एम्बुलेंस)
• निकटतम अस्पताल जाएं
• व्यक्ति को स्थिर रखें
• सांस लेने में मदद करें

**आपातकालीन नंबर:**
• 108 - एम्बुलेंस
• 102 - स्वास्थ्य हेल्पलाइन
• 100 - पुलिस

**चेतावनी:** समय बर्बाद न करें, तुरंत चिकित्सा सहायता लें!"""
        else:
            return """🚨 **EMERGENCY - Take Immediate Action!**

**Do Immediately:**
• Call 108 (Ambulance)
• Go to nearest hospital
• Keep person stable
• Help with breathing if needed

**Emergency Numbers:**
• 108 - Ambulance
• 102 - Health Helpline
• 100 - Police

**WARNING:** Don't waste time, get medical help immediately!"""
    
    def get_general_health_advice(self, language):
        """Generate general health advice when no specific symptoms detected"""
        if language == 'hi':
            return """🏥 **सामान्य स्वास्थ्य सलाह:**

**दैनिक स्वास्थ्य युक्तियां:**
• दिन में 8-10 गिलास पानी पिएं
• नियमित हाथ धोएं
• संतुलित आहार लें
• पर्याप्त नींद लें (7-8 घंटे)
• नियमित व्यायाम करें

**यदि आप बीमार महसूस कर रहे हैं:**
• अपने लक्षणों को विस्तार से बताएं
• कितने दिन से परेशानी है, यह बताएं
• कोई दवा ले रहे हैं तो बताएं

**आपातकाल:** 108 | **स्वास्थ्य हेल्पलाइन:** 102"""
        else:
            return """🏥 **General Health Advice:**

**Daily Health Tips:**
• Drink 8-10 glasses of water daily
• Wash hands regularly
• Eat balanced diet
• Get adequate sleep (7-8 hours)
• Exercise regularly

**If you're feeling unwell:**
• Describe your symptoms in detail
• Mention how many days you've had the problem
• Tell if you're taking any medications

**Emergency:** 108 | **Health Helpline:** 102"""
    
    def get_error_response(self, language):
        """Generate error response"""
        if language == 'hi':
            return """क्षमा करें, कोई तकनीकी समस्या हुई है। 

**कृपया फिर से कोशिश करें या:**
• आपातकाल के लिए 108 कॉल करें
• स्वास्थ्य हेल्पलाइन 102 पर कॉल करें
• अपने लक्षण सरल शब्दों में बताएं"""
        else:
            return """Sorry, I encountered a technical problem. 

**Please try again or:**
• Call 108 for emergency
• Call health helpline 102
• Describe your symptoms in simple words"""
    
    def get_simple_symptom_advice(self, symptoms):
        """Get simplified symptom advice for SMS"""
        symptoms_lower = symptoms.lower()
        
        if 'fever' in symptoms_lower or 'बुखार' in symptoms_lower:
            return "FEVER: Rest, fluids, paracetamol 500mg/6-8hrs. See doctor if >3days or >103F."
        
        elif 'cough' in symptoms_lower or 'खांसी' in symptoms_lower:
            return "COUGH: Steam inhalation, warm water, throat lozenges. See doctor if >2weeks."
        
        elif 'headache' in symptoms_lower or 'सिरदर्द' in symptoms_lower:
            return "HEADACHE: Rest in dark room, cold compress, paracetamol. See doctor if severe."
        
        elif 'stomach' in symptoms_lower or 'पेट' in symptoms_lower:
            return "STOMACH PAIN: Warm water, light foods, rest. See doctor if severe/vomiting."
        
        else:
            return "General: Rest, fluids, monitor symptoms. Call 108 if emergency, see doctor if worsening."