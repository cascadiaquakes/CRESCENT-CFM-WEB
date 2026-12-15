# CHECKED OK
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from routes import router

app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)

# Mounting static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Include the router
app.include_router(router)


# Browser hardening headers. No full CSP: pages use inline scripts and third-party CDNs.
@app.middleware("http")
async def security_headers(request, call_next):
    response = await call_next(request)
    response.headers.update({
        "Strict-Transport-Security": "max-age=31536000",
        "X-Content-Type-Options": "nosniff",
        "X-Frame-Options": "SAMEORIGIN",
        "Content-Security-Policy": "frame-ancestors 'self'",
        "Referrer-Policy": "strict-origin-when-cross-origin",
        "Permissions-Policy": "camera=(), microphone=(), geolocation=()",
    })
    return response
