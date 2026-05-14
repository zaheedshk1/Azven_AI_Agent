Write-Host "=== Multi-Domain AI Agent Platform - Professional Edition ===" -ForegroundColor Cyan
Write-Host "Starting System Components..." -ForegroundColor Yellow

# Start Backend (FastAPI)
Write-Host "`n1. Starting Backend on http://localhost:8000" -ForegroundColor Green
Write-Host "Run this in a separate terminal:"
Write-Host "python -m uvicorn src.api.main:app --reload" -ForegroundColor White

# Start Frontend (Vite)
Write-Host "`n2. Starting Frontend on http://localhost:5173" -ForegroundColor Green
Write-Host "Run this in a separate terminal:"
Write-Host "cd frontend; npm run dev" -ForegroundColor White

Write-Host "`nSystem ready for Phase 12 validation." -ForegroundColor Cyan
