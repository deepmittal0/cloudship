# Run the API
Start with `python server.py` and open http://127.0.0.1:8000/health. The default bind address is loopback. The report endpoint is /report. Import [openapi.json](openapi.json) into Swagger Editor for the contract.
    
Build with `docker build -t portfolio-demo .` and start with `docker run --rm -p 127.0.0.1:8000:8000 portfolio-demo`. The application uses synthetic read-only inputs and needs no API keys. It has no user authentication. Use a TLS proxy, authentication and access logs before exposing private business data.
