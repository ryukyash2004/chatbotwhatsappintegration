# sms_bot.py - SMS Fallback System
import logging

logger = logging.getLogger(__name__)

class SMSBot:
    def __init__(self):
        self.sms_commands = {
            'HELP': 'Available: SYMPTOM <symptoms>, VACCINE <age>, EMERGENCY, TIPS. Ex: SYMPTOM fever cough',
            'EMERGENCY': '🚨 EMERGENCY: Call 108 (Ambulance), 102 (Health), Nearest hospital immediately!',
            'TIPS': 'Daily: Drink 8 glasses water, wash hands frequently, eat balanced diet, exercise 30min'
        }
    
    def process_sms(self, message, phone_number, symptom_checker, language_manager, vaccination_data, emergency_contacts):
        """Process SMS message with simplified commands"""
        try:
            message = message.strip().upper()
            
            # Check for predefined commands
            if message in self.sms_commands:
                return self.sms_commands[message]
            
            # Parse command with parameters
            parts = message.split(' ', 1)
            command = parts[0]
            params = parts[1] if len(parts) > 1 else ""
            
            if command == 'SYMPTOM' and params:
                return self.process_symptom_sms(params, symptom_checker)
            
            elif command == 'VACCINE' and params:
                return self.process_vaccine_sms(params, vaccination_data)
            
            elif command == 'EMERGENCY':
                return emergency_contacts.get_sms_emergency_contacts()
            
            else:
                # Try to process as regular health query (simplified)
                detected_language = language_manager.detect_language(message)
                response = symptom_checker.analyze_symptoms(message, detected_language)
                # Truncate for SMS (160 char limit)
                return response[:150] + "..." if len(response) > 150 else response
                
        except Exception as e:
            logger.error(f"Error processing SMS: {str(e)}")
            return "Error processing message. Send HELP for commands or call 108 for emergency."
    
    def process_symptom_sms(self, symptoms, symptom_checker):
        """Process symptom query for SMS (simplified response)"""
        try:
            response = symptom_checker.get_simple_symptom_advice(symptoms)
            return response[:150] + "..." if len(response) > 150 else response
        except:
            return "Common advice: Rest, fluids, paracetamol if fever. See doctor if severe."
    
    def process_vaccine_sms(self, age_info, vaccination_data):
        """Process vaccination query for SMS"""
        try:
            # Extract age
            import re
            age_match = re.search(r'\d+', age_info)
            if age_match:
                age = int(age_match.group())
                # Assume months if < 24, years if >= 2
                age_months = age if age < 24 else age * 12
                response = vaccination_data.get_sms_vaccination_info(age_months)
                return response[:150] + "..." if len(response) > 150 else response
            else:
                return "Send: VACCINE <age> (Ex: VACCINE 6months or VACCINE 2years)"
        except:
            return "Vaccination info error. Consult nearest health center."