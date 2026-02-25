from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# ROUTES
from api.routes_scan import router as scan_router
from api.routes_analysis import router as analysis_router
from api.routes_remediation import router as remediation_router
from api.routes_validation import router as validation_router
from api.routes_full_scan import router as full_scan_router

app = FastAPI(title="Quantum Risk Platform")

# ✅ CORS MIDDLEWARE (VERY IMPORTANT — MUST BE BEFORE ROUTES)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # safer than "*"
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ROUTERS
app.include_router(scan_router)
app.include_router(analysis_router)
app.include_router(remediation_router)
app.include_router(validation_router)
app.include_router(full_scan_router)


@app.get("/")
def root():
    return {"message": "Quantum Risk Platform Running 🚀"}