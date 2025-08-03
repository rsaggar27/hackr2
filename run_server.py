#!/usr/bin/env python3
"""
Startup script for the FastAPI server.
Run this from the fastapi_backend directory.
"""

import uvicorn
import sys
import os

# Add the app directory to Python path
sys.path.append('app')

if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8001,
        reload=True,
        reload_dirs=["app"]
    ) 