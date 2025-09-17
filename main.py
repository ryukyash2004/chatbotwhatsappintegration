from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware

# Create your FastAPI app
app = FastAPI(
    title="Health Bot API",
    description="WhatsApp/SMS Health Assistant for Rural Communities",
    version="1.0.0"
)

# Add CORS middleware (allows web browsers to access your API)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify exact domains
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Your first endpoint - test if the bot is working
@app.get("/")
async def health_check():
    return {
        "status": "healthy", 
        "message": "Health Bot API is running!",
        "version": "1.0.0"
    }

# Test endpoint for health queries
@app.post("/api/health-query")
async def process_health_query(request: Request):
    # This is where WhatsApp messages will come
    data = await request.json()
    
    return {
        "status": "received",
        "message": "Query processed successfully",
        "data": data
    }