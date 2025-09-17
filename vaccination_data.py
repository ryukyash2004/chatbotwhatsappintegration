# vaccination_data.py - Vaccination Schedule Database
from datetime import datetime, timedelta
import logging

logger = logging.getLogger(__name__)

class VaccinationData:
    def __init__(self):
        self.vaccination_schedule = self.load_vaccination_schedule()
        self.vaccine_info = self.load_vaccine_info()
    
    def load_vaccination_schedule(self):
        """Load comprehensive vaccination schedule"""
        return {
            'infant': [  # 0-2 years
                {
                    'age_months': 0,
                    'age_display': {'en': 'Birth', 'hi': 'जन्म के समय'},
                    'vaccines': [
                        {
                            'name': 'BCG',
                            'full_name': {'en': 'Bacillus Calmette-Guérin', 'hi': 'बीसीजी'},
                            'protects_against': {'en': 'Tuberculosis', 'hi': 'तपेदिक'},
                            'dose_number': 1,
                            'route': 'Intradermal'
                        },
                        {
                            'name': 'OPV-0',
                            'full_name': {'en': 'Oral Polio Vaccine (Birth dose)', 'hi': 'ओरल पोलियो वैक्सीन (जन्म खुराक)'},
                            'protects_against': {'en': 'Poliomyelitis', 'hi': 'पोलियो'},
                            'dose_number': 1,
                            'route': 'Oral'
                        },
                        {
                            'name': 'Hepatitis B-0',
                            'full_name': {'en': 'Hepatitis B (Birth dose)', 'hi': 'हेपेटाइटिस बी (जन्म खुराक)'},
                            'protects_against': {'en': 'Hepatitis B', 'hi': 'हेपेटाइटिस बी'},
                            'dose_number': 1,
                            'route': 'Intramuscular'
                        }
                    ]
                },
                {
                    'age_months': 1.5,
                    'age_display': {'en': '6 weeks', 'hi': '6 सप्ताह'},
                    'vaccines': [
                        {
                            'name': 'OPV-1',
                            'full_name': {'en': 'Oral Polio Vaccine (1st dose)', 'hi': 'ओरल पोलियो वैक्सीन (पहली खुराक)'},
                            'protects_against': {'en': 'Poliomyelitis', 'hi': 'पोलियो'},
                            'dose_number': 2,
                            'route': 'Oral'
                        },
                        {
                            'name': 'DPT-1',
                            'full_name': {'en': 'Diphtheria, Pertussis, Tetanus (1st dose)', 'hi': 'डिप्थीरिया, पर्टुसिस, टेटनस (पहली खुराक)'},
                            'protects_against': {'en': 'Diphtheria, Whooping cough, Tetanus', 'hi': 'डिप्थीरिया, काली खांसी, टेटनस'},
                            'dose_number': 1,
                            'route': 'Intramuscular'
                        },
                        {
                            'name': 'Hepatitis B-1',
                            'full_name': {'en': 'Hepatitis B (1st dose)', 'hi': 'हेपेटाइटिस बी (पहली खुराक)'},
                            'protects_against': {'en': 'Hepatitis B', 'hi': 'हेपेटाइटिस बी'},
                            'dose_number': 2,
                            'route': 'Intramuscular'
                        },
                        {
                            'name': 'Hib-1',
                            'full_name': {'en': 'Haemophilus influenzae type b (1st dose)', 'hi': 'हीमोफिलस इन्फ्लूएंजा टाइप बी (पहली खुराक)'},
                            'protects_against': {'en': 'Haemophilus influenzae type b', 'hi': 'हीमोफिलस इन्फ्लूएंजा टाइप बी'},
                            'dose_number': 1,
                            'route': 'Intramuscular'
                        }
                    ]
                },
                {
                    'age_months': 2.5,
                    'age_display': {'en': '10 weeks', 'hi': '10 सप्ताह'},
                    'vaccines': [
                        {
                            'name': 'OPV-2',
                            'full_name': {'en': 'Oral Polio Vaccine (2nd dose)', 'hi': 'ओरल पोलियो वैक्सीन (दूसरी खुराक)'},
                            'protects_against': {'en': 'Poliomyelitis', 'hi': 'पोलियो'},
                            'dose_number': 3,
                            'route': 'Oral'
                        },
                        {
                            'name': 'DPT-2',
                            'full_name': {'en': 'Diphtheria, Pertussis, Tetanus (2nd dose)', 'hi': 'डिप्थीरिया, पर्टुसिस, टेटनस (दूसरी खुराक)'},
                            'protects_against': {'en': 'Diphtheria, Whooping cough, Tetanus', 'hi': 'डिप्थीरिया, काली खांसी, टेटनस'},
                            'dose_number': 2,
                            'route': 'Intramuscular'
                        },
                        {
                            'name': 'Hepatitis B-2',
                            'full_name': {'en': 'Hepatitis B (2nd dose)', 'hi': 'हेपेटाइटिस बी (दूसरी खुराक)'},
                            'protects_against': {'en': 'Hepatitis B', 'hi': 'हेपेटाइटिस बी'},
                            'dose_number': 3,
                            'route': 'Intramuscular'
                        },
                        {
                            'name': 'Hib-2',
                            'full_name': {'en': 'Haemophilus influenzae type b (2nd dose)', 'hi': 'हीमोफिलस इन्फ्लूएंजा टाइप बी (दूसरी खुराक)'},
                            'protects_against': {'en': 'Haemophilus influenzae type b', 'hi': 'हीमोफिलस इन्फ्लूएंजा टाइप बी'},
                            'dose_number': 2,
                            'route': 'Intramuscular'
                        }
                    ]
                },
                {
                    'age_months': 3.5,
                    'age_display': {'en': '14 weeks', 'hi': '14 सप्ताह'},
                    'vaccines': [
                        {
                            'name': 'OPV-3',
                            'full_name': {'en': 'Oral Polio Vaccine (3rd dose)', 'hi': 'ओरल पोलियो वैक्सीन (तीसरी खुराक)'},
                            'protects_against': {'en': 'Poliomyelitis', 'hi': 'पोलियो'},
                            'dose_number': 4,
                            'route': 'Oral'
                        },
                        {
                            'name': 'DPT-3',
                            'full_name': {'en': 'Diphtheria, Pertussis, Tetanus (3rd dose)', 'hi': 'डिप्थीरिया, पर्टुसिस, टेटनस (तीसरी खुराक)'},
                            'protects_against': {'en': 'Diphtheria, Whooping cough, Tetanus', 'hi': 'डिप्थीरिया, काली खांसी, टेटनस'},
                            'dose_number': 3,
                            'route': 'Intramuscular'
                        },
                        {
                            'name': 'Hepatitis B-3',
                            'full_name': {'en': 'Hepatitis B (3rd dose)', 'hi': 'हेपेटाइटिस बी (तीसरी खुराक)'},
                            'protects_against': {'en': 'Hepatitis B', 'hi': 'हेपेटाइटिस बी'},
                            'dose_number': 4,
                            'route': 'Intramuscular'
                        },
                        {
                            'name': 'Hib-3',
                            'full_name': {'en': 'Haemophilus influenzae type b (3rd dose)', 'hi': 'हीमोफिलस इन्फ्लूएंजा टाइप बी (तीसरी खुराक)'},
                            'protects_against': {'en': 'Haemophilus influenzae type b', 'hi': 'हीमोफिलस इन्फ्लूएंजा टाइप बी'},
                            'dose_number': 3,
                            'route': 'Intramuscular'
                        }
                    ]
                },
                {
                    'age_months': 9,
                    'age_display': {'en': '9 months', 'hi': '9 महीने'},
                    'vaccines': [
                        {
                            'name': 'MMR-1',
                            'full_name': {'en': 'Measles, Mumps, Rubella (1st dose)', 'hi': 'खसरा, कंठमाला, रूबेला (पहली खुराक)'},
                            'protects_against': {'en': 'Measles, Mumps, Rubella', 'hi': 'खसरा, कंठमाला, रूबेला'},
                            'dose_number': 1,
                            'route': 'Subcutaneous'
                        }
                    ]
                },
                {
                    'age_months': 15,
                    'age_display': {'en': '15 months', 'hi': '15 महीने'},
                    'vaccines': [
                        {
                            'name': 'MMR-2',
                            'full_name': {'en': 'Measles, Mumps, Rubella (2nd dose)', 'hi': 'खसरा, कंठमाला, रूबेला (दूसरी खुराक)'},
                            'protects_against': {'en': 'Measles, Mumps, Rubella', 'hi': 'खसरा, कंठमाला, रूबेला'},
                            'dose_number': 2,
                            'route': 'Subcutaneous'
                        }
                    ]
                },
                {
                    'age_months': 18,
                    'age_display': {'en': '18 months', 'hi': '18 महीने'},
                    'vaccines': [
                        {
                            'name': 'DPT Booster-1',
                            'full_name': {'en': 'DPT Booster (1st)', 'hi': 'डीपीटी बूस्टर (पहला)'},
                            'protects_against': {'en': 'Diphtheria, Whooping cough, Tetanus', 'hi': 'डिप्थीरिया, काली खांसी, टेटनस'},
                            'dose_number': 4,
                            'route': 'Intramuscular'
                        },
                        {
                            'name': 'OPV Booster',
                            'full_name': {'en': 'OPV Booster', 'hi': 'ओपीवी बूस्टर'},
                            'protects_against': {'en': 'Poliomyelitis', 'hi': 'पोलियो'},
                            'dose_number': 5,
                            'route': 'Oral'
                        }
                    ]
                }
            ],
            'child': [  # 2-18 years
                {
                    'age_months': 60,  # 5 years
                    'age_display': {'en': '5 years', 'hi': '5 साल'},
                    'vaccines': [
                        {
                            'name': 'DPT Booster-2',
                            'full_name': {'en': 'DPT Booster (2nd)', 'hi': 'डीपीटी बूस्टर (दूसरा)'},
                            'protects_against': {'en': 'Diphtheria, Whooping cough, Tetanus', 'hi': 'डिप्थीरिया, काली खांसी, टेटनस'},
                            'dose_number': 5,
                            'route': 'Intramuscular'
                        }
                    ]
                },
                {
                    'age_months': 120,  # 10 years
                    'age_display': {'en': '10 years', 'hi': '10 साल'},
                    'vaccines': [
                        {
                            'name': 'Td',
                            'full_name': {'en': 'Tetanus, Diphtheria', 'hi': 'टेटनस, डिप्थीरिया'},
                            'protects_against': {'en': 'Tetanus, Diphtheria', 'hi': 'टेटनस, डिप्थीरिया'},
                            'dose_number': 1,
                            'route': 'Intramuscular'
                        }
                    ]
                },
                {
                    'age_months': 192,  # 16 years
                    'age_display': {'en': '16 years', 'hi': '16 साल'},
                    'vaccines': [
                        {
                            'name': 'Td',
                            'full_name': {'en': 'Tetanus, Diphtheria (Booster)', 'hi': 'टेटनस, डिप्थीरिया (बूस्टर)'},
                            'protects_against': {'en': 'Tetanus, Diphtheria', 'hi': 'टेटनस, डिप्थीरिया'},
                            'dose_number': 2,
                            'route': 'Intramuscular'
                        }
                    ]
                }
            ],
            'adult': [  # 18+ years
                {
                    'age_months': 216,  # 18 years
                    'age_display': {'en': 'Every 10 years', 'hi': 'हर 10 साल में'},
                    'vaccines': [
                        {
                            'name': 'Td/Tdap',
                            'full_name': {'en': 'Tetanus, Diphtheria, Pertussis', 'hi': 'टेटनस, डिप्थीरिया, पर्टुसिस'},
                            'protects_against': {'en': 'Tetanus, Diphtheria, Whooping cough', 'hi': 'टेटनस, डिप्थीरिया, काली खांसी'},
                            'dose_number': 'Booster every 10 years',
                            'route': 'Intramuscular'
                        }
                    ]
                }
            ],
            'seasonal': [  # Seasonal vaccines
                {
                    'name': 'Influenza',
                    'full_name': {'en': 'Seasonal Influenza Vaccine', 'hi': 'मौसमी इन्फ्लूएंजा वैक्सीन'},
                    'protects_against': {'en': 'Seasonal Flu', 'hi': 'मौसमी फ्लू'},
                    'frequency': {'en': 'Annually', 'hi': 'वार्षिक'},
                    'best_time': {'en': 'October-November', 'hi': 'अक्टूबर-नवंबर'},
                    'route': 'Intramuscular'
                }
            ]
        }
    
    def load_vaccine_info(self):
        """Load detailed vaccine information"""
        return {
            'BCG': {
                'side_effects': {
                    'en': 'Small scar at injection site, mild swelling',
                    'hi': 'इंजेक्शन की जगह छोटा निशान, हल्की सूजन'
                },
                'contraindications': {
                    'en': 'Immunocompromised individuals, active tuberculosis',
                    'hi': 'कमजोर प्रतिरक्षा वाले व्यक्ति, सक्रिय तपेदिक'
                }
            },
            'DPT': {
                'side_effects': {
                    'en': 'Mild fever, local swelling, fussiness',
                    'hi': 'हल्का बुखार, स्थानीय सूजन, चिड़चिड़ाहट'
                },
                'contraindications': {
                    'en': 'Previous severe allergic reaction',
                    'hi': 'पहले गंभीर एलर्जी की प्रतिक्रिया'
                }
            },
            'MMR': {
                'side_effects': {
                    'en': 'Mild fever, rash, joint pain',
                    'hi': 'हल्का बुखार, दाने, जोड़ों में दर्द'
                },
                'contraindications': {
                    'en': 'Pregnancy, immunocompromised individuals',
                    'hi': 'गर्भावस्था, कमजोर प्रतिरक्षा वाले व्यक्ति'
                }
            }
        }
    
    def get_vaccination_schedule(self, age_months, language='en'):
        """Get vaccination schedule for specific age"""
        try:
            # Determine age category
            if age_months <= 24:
                category = 'infant'
            elif age_months <= 216:  # 18 years
                category = 'child'
            else:
                category = 'adult'
            
            # Find vaccines due at this age or overdue
            due_vaccines = []
            completed_vaccines = []
            upcoming_vaccines = []
            
            schedule = self.vaccination_schedule.get(category, [])
            
            for entry in schedule:
                if entry['age_months'] <= age_months:
                    # Vaccines that should be completed by now
                    for vaccine in entry['vaccines']:
                        completed_vaccines.append({
                            'name': vaccine['name'],
                            'age': entry['age_display'][language],
                            'status': 'due' if entry['age_months'] == age_months else 'overdue'
                        })
                elif entry['age_months'] > age_months:
                    # Upcoming vaccines
                    for vaccine in entry['vaccines']:
                        upcoming_vaccines.append({
                            'name': vaccine['name'],
                            'age': entry['age_display'][language],
                            'months_until_due': entry['age_months'] - age_months
                        })
            
            return self.format_vaccination_response(
                age_months, due_vaccines, completed_vaccines, 
                upcoming_vaccines[:3], language  # Limit to next 3 upcoming
            )
            
        except Exception as e:
            logger.error(f"Error getting vaccination schedule: {str(e)}")
            return self.get_vaccination_error_response(language)
    
    def format_vaccination_response(self, age_months, due_vaccines, completed_vaccines, upcoming_vaccines, language):
        """Format vaccination response"""
        try:
            response_parts = []
            
            # Header
            if language == 'hi':
                response_parts.append(f"💉 **टीकाकरण की जानकारी ({age_months} महीने के लिए):**\n")
            else:
                response_parts.append(f"💉 **Vaccination Information (for {age_months} months):**\n")
            
            # Due vaccines
            if due_vaccines:
                response_parts.append("🔴 **तुरंत आवश्यक टीके:**" if language == 'hi' else "🔴 **Vaccines Due Now:**")
                for vaccine in due_vaccines:
                    response_parts.append(f"• {vaccine['name']} - {vaccine['age']}")
                response_parts.append("")
            
            # Completed vaccines
            if completed_vaccines:
                response_parts.append("✅ **पूरे किए जाने वाले टीके:**" if language == 'hi' else "✅ **Vaccines That Should Be Completed:**")
                for vaccine in completed_vaccines[-5:]:  # Show last 5
                    response_parts.append(f"• {vaccine['name']} - {vaccine['age']}")
                response_parts.append("")
            
            # Upcoming vaccines
            if upcoming_vaccines:
                response_parts.append("📅 **आने वाले टीके:**" if language == 'hi' else "📅 **Upcoming Vaccines:**")
                for vaccine in upcoming_vaccines:
                    months_text = f"{vaccine['months_until_due']} महीने में" if language == 'hi' else f"in {vaccine['months_until_due']} months"
                    response_parts.append(f"• {vaccine['name']} - {vaccine['age']} ({months_text})")
                response_parts.append("")
            
            # Important notes
            if language == 'hi':
                response_parts.append("⚠️ **महत्वपूर्ण:**")
                response_parts.append("• टीकाकरण कार्ड अपने साथ रखें")
                response_parts.append("• किसी भी टीके से पहले डॉक्टर से सलाह लें")
                response_parts.append("• टीके के बाद 30 मिनट अस्पताल में रुकें")
                response_parts.append("\n📍 निकटतम स्वास्थ्य केंद्र या अस्पताल जाएं")
            else:
                response_parts.append("⚠️ **Important:**")
                response_parts.append("• Keep vaccination card with you")
                response_parts.append("• Consult doctor before any vaccination")
                response_parts.append("• Stay at hospital for 30 minutes after vaccination")
                response_parts.append("\n📍 Visit nearest health center or hospital")
            
            return "\n".join(response_parts)
            
        except Exception as e:
            logger.error(f"Error formatting vaccination response: {str(e)}")
            return self.get_vaccination_error_response(language)
    
    def get_general_vaccination_info(self, language='en'):
        """Get general vaccination information"""
        if language == 'hi':
            return """💉 **सामान्य टीकाकरण जानकारी:**

**टीकाकरण क्यों जरूरी है:**
• गंभीर बीमारियों से बचाव
• समुदायिक सुरक्षा
• बच्चों की रक्षा

**मुख्य टीके:**
• जन्म के समय: BCG, OPV, Hepatitis B
• 6 सप्ताह: DPT, OPV, Hepatitis B
• 9 महीने: MMR (खसरा, कंठमाला, रूबेला)
• 18 महीने: DPT और OPV बूस्टर

**टीकाकरण के बाद:**
• हल्का बुखार हो सकता है
• इंजेक्शन वाली जगह दर्द हो सकता है
• 30 मिनट अस्पताल में रुकें

**अधिक जानकारी के लिए:**
अपने बच्चे की उम्र बताएं: "6 महीने के बच्चे के लिए टीका"

📞 आपातकाल: 108 | स्वास्थ्य हेल्पलाइन: 102"""
        else:
            return """💉 **General Vaccination Information:**

**Why Vaccination is Important:**
• Protection from serious diseases
• Community immunity
• Child protection

**Key Vaccines:**
• Birth: BCG, OPV, Hepatitis B
• 6 weeks: DPT, OPV, Hepatitis B
• 9 months: MMR (Measles, Mumps, Rubella)
• 18 months: DPT and OPV Booster

**After Vaccination:**
• Mild fever may occur
• Pain at injection site possible
• Stay at hospital for 30 minutes

**For More Information:**
Mention your child's age: "vaccine for 6 month baby"

📞 Emergency: 108 | Health Helpline: 102"""
    
    def get_sms_vaccination_info(self, age_months):
        """Get simplified vaccination info for SMS"""
        try:
            if age_months <= 1:
                return "Birth vaccines: BCG, OPV, Hepatitis B. Visit health center immediately."
            elif age_months <= 2:
                return "6 week vaccines due: DPT-1, OPV-1, Hepatitis B-1, Hib-1. Visit health center."
            elif age_months <= 3:
                return "10 week vaccines due: DPT-2, OPV-2, Hepatitis B-2, Hib-2. Don't delay."
            elif age_months <= 4:
                return "14 week vaccines due: DPT-3, OPV-3, Hepatitis B-3, Hib-3. Complete series."
            elif age_months <= 9:
                return "Next due at 9 months: MMR vaccine. Very important for measles protection."
            elif age_months <= 15:
                return "MMR-2 due at 15 months. Complete MMR series for full protection."
            elif age_months <= 18:
                return "18 month boosters due: DPT and OPV. Maintain immunity."
            elif age_months <= 60:
                return "Next due at 5 years: DPT booster. School entry requirement."
            else:
                return "Td vaccine every 10 years. Consult doctor for adult vaccinations."
        except:
            return "Visit nearest health center for vaccination information."
    
    def get_vaccination_error_response(self, language):
        """Get error response for vaccination queries"""
        if language == 'hi':
            return """क्षमा करें, टीकाकरण की जानकारी प्राप्त करने में समस्या हुई।

**कृपया करें:**
• निकटतम स्वास्थ्य केंद्र जाएं
• अपना टीकाकरण कार्ड ले जाएं
• बच्चे की सही उम्र बताएं

📞 स्वास्थ्य हेल्पलाइन: 102"""
        else:
            return """Sorry, there was an error getting vaccination information.

**Please:**
• Visit nearest health center
• Bring vaccination card
• Provide correct child's age

📞 Health Helpline: 102"""