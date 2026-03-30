from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Dict
from pydantic import BaseModel

from . import models, database
from .services.research_service import ResearchService

# Create database tables
models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="Startup Intelligence Research Assistant")
research_service = ResearchService()

class StartupList(BaseModel):
    names: List[str]

class ChatQuery(BaseModel):
    query: str

@app.post("/api/research")
async def research_startups(startup_list: StartupList, db: Session = Depends(database.get_db)):
    """Research multiple startups concurrently."""
    try:
        results = await research_service.research_multiple_startups(startup_list.names)
        
        # Store results in database
        for result in results:
            startup = models.Startup(**result)
            db.add(startup)
        
        db.commit()
        return {"status": "success", "results": results}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/startups")
def get_startups(db: Session = Depends(database.get_db)):
    """Get all researched startups."""
    startups = db.query(models.Startup).all()
    return startups

@app.get("/api/startups/{startup_id}")
def get_startup(startup_id: int, db: Session = Depends(database.get_db)):
    """Get detailed information about a specific startup."""
    startup = db.query(models.Startup).filter(models.Startup.id == startup_id).first()
    if not startup:
        raise HTTPException(status_code=404, detail="Startup not found")
    return startup

@app.post("/api/chat")
async def chat_query(query: ChatQuery, db: Session = Depends(database.get_db)):
    """Chat-based query interface for startup analytics."""
    try:
        # Get available startup names
        startup_names = [startup.name for startup in db.query(models.Startup).all()]
        
        # Create prompt with context
        prompt = f"Query about startups {', '.join(startup_names)}: {query.query}"
        
        # Get response from AI
        response = await research_service.predict(prompt)
        return {"response": response}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Add a simple root endpoint with documentation link
@app.get("/")
def read_root():
    return {"message": "Welcome to the Startup Intelligence Research Assistant API", 
            "docs": "/docs"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000) 