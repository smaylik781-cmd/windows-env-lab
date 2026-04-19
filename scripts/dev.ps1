Write-Host "Starting development server..." -ForegroundColor Cyan
python -m uvicorn src.main:app --reload --port 8000