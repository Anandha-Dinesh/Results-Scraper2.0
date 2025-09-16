import asyncio, sys

# Ensure SelectorEventLoopPolicy inside this subprocess too
if sys.platform.startswith("win"):
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
    print("Router file - Event loop set to:", type(asyncio.get_event_loop_policy()).__name__)

from fastapi import (APIRouter, HTTPException, File, UploadFile, Form)
from fastapi.responses import JSONResponse
import pandas as pd
from playwright.async_api import async_playwright  # Now we can use async version

from app.services.scraper import scraper,thread_pool
from app.services.file_reader import read_input_file
from app.services.extract_extension import extract_extension
from app.config import settings

router = APIRouter()
from app.services import test




# Backup solution using sync Playwright in thread pool (if async still fails)



@router.post("/processing")
async def excel_reader_backup(
        file: UploadFile = File(...),
        category: str = Form(...)
):
    """Backup endpoint using sync Playwright if async version fails"""
    print("Using backup sync Playwright method...")

    try:
        # File processing (same as the main endpoint)
        contents = await file.read()
        if not contents:
            raise HTTPException(status_code=400, detail="Uploaded file is empty")

        ext = extract_extension(file.filename)
        if ext == 'Unknown':
            raise HTTPException(status_code=400, detail="Unsupported file type.")

        df = await read_input_file(contents, category, ext)
        url = settings.SITES.get(category)

        response_data = {
            "filename": file.filename,
            "category": category,
            "rows": df.shape[0],
            "columns": df.shape[1],
            "url": url,
            "page_title": "N/A",
            "method": "sync_backup"
        }

        if url:
            try:
                # Use sync Playwright in thread pool as backup
                loop = asyncio.get_event_loop()
                page_title = await loop.run_in_executor(thread_pool, scraper, url)
                response_data["page_title"] = page_title
                response_data["scraping_status"] = "success" if not page_title.startswith("Error:") else "failed"
            except Exception as e:
                response_data["page_title"] = f"Backup failed: {str(e)}"
                response_data["scraping_status"] = "failed"

        return JSONResponse(content=response_data)

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))