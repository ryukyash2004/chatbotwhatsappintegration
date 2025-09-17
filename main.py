# main.py - FastAPI Backend Server
from fastapi import FastAPI, HTTPException, Request, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import PlainTextResponse
from pydantic import BaseModel
from typing import Optional
import json
import logging
from datetime import datetime

# Import our custom modules
from whatsapp_bot import WhatsAppBot
from sms_bot import SMSBot
from symptom_checker import SymptomChecker
from language_manager import LanguageManager
from vaccination_data import VaccinationData
from emergency_contacts import EmergencyContacts

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create FastAPI app
app = FastAPI(
    title="Rural Health Bot API",
    description="WhatsApp/SMS Health Assistant for Rural Communities - Phase 1",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize bot components
whatsapp_bot = WhatsAppBot()
sms_bot = SMSBot()
symptom_checker = SymptomChecker()
language_manager = LanguageManager()
vaccination_data = VaccinationData()
emergency_contacts = EmergencyContacts()

# Pydantic models for API requests
class HealthQuery(BaseModel):
    message: str
    language: Optional[str] = None
    phone_number: Optional[str] = None

# =============================================================================
# API Endpoints
# =============================================================================

@app.get("/")
async def health_check():
    """Basic health check endpoint"""
    return {
        "status": "healthy",
        "message": "Rural Health Bot API is running!",
        "version": "1.0.0",
        "timestamp": datetime.now().isoformat()
    }

@app.post("/api/test-health-query")
async def test_health_query(query: HealthQuery):
    """Test endpoint for health queries (for development)"""
    try:
        # Detect language if not provided
        detected_language = query.language or language_manager.detect_language(query.message)
        
        # Process the health query
        response = symptom_checker.analyze_symptoms(query.message, detected_language)
        
        return {
            "status": "success",
            "original_message": query.message,
            "detected_language": detected_language,
            "response": response,
            "timestamp": datetime.now().isoformat()
        }
        
    except Exception as e:
        logger.error(f"Error processing health query: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/webhook/whatsapp")
async def whatsapp_webhook(request: Request):
    """WhatsApp webhook endpoint"""
    try:
        # Parse form data (Twilio sends form-encoded data)
        form_data = await request.form()
        
        # Extract message details
        incoming_message = form_data.get("Body", "").strip()
        from_number = form_data.get("From", "")
        to_number = form_data.get("To", "")
        
        logger.info(f"WhatsApp message from {from_number}: {incoming_message}")
        
        # Process the message
        response_message = whatsapp_bot.process_message(
            incoming_message, 
            from_number,
            symptom_checker,
            language_manager,
            vaccination_data,
            emergency_contacts
        )
        
        # Return TwiML response
        twiml_response = f"""<?xml version="1.0" encoding="UTF-8"?>
<Response>
    <Message>{response_message}</Message>
</Response>"""
        
        return PlainTextResponse(twiml_response, media_type="application/xml")
        
    except Exception as e:
        logger.error(f"Error processing WhatsApp message: {str(e)}")
        error_response = """<?xml version="1.0" encoding="UTF-8"?>
<Response>
    <Message>Sorry, I'm experiencing technical difficulties. Please try again later or contact emergency services if urgent.</Message>
</Response>"""
        return PlainTextResponse(error_response, media_type="application/xml")

@app.post("/webhook/sms")
async def sms_webhook(request: Request):
    """SMS webhook endpoint"""
    try:
        form_data = await request.form()
        
        incoming_message = form_data.get("Body", "").strip()
        from_number = form_data.get("From", "")
        
        logger.info(f"SMS from {from_number}: {incoming_message}")
        
        # Process SMS message
        response_message = sms_bot.process_sms(
            incoming_message,
            from_number,
            symptom_checker,
            language_manager,
            vaccination_data,
            emergency_contacts
        )
        
        # Return TwiML response
        twiml_response = f"""<?xml version="1.0" encoding="UTF-8"?>
<Response>
    <Message>{response_message}</Message>
</Response>"""
        
        return PlainTextResponse(twiml_response, media_type="application/xml")
        
    except Exception as e:
        logger.error(f"Error processing SMS: {str(e)}")
        return PlainTextResponse("Error processing message", status_code=500)

@app.get("/api/vaccination/{age_months}")
async def get_vaccination_info(age_months: int, language: str = "en"):
    """Get vaccination information for specific age"""
    try:
        vax_info = vaccination_data.get_vaccination_schedule(age_months, language)
        return {
            "status": "success",
            "age_months": age_months,
            "language": language,
            "vaccination_info": vax_info
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/emergency/{region}")
async def get_emergency_contacts(region: str = "general", language: str = "en"):
    """Get emergency contacts for a region"""
    try:
        contacts = emergency_contacts.get_contacts(region, language)
        return {
            "status": "success",
            "region": region,
            "language": language,
            "emergency_contacts": contacts
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)