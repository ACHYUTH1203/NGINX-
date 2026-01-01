# Nginx Capabilities

This repository is a hands-on learning project created to understand how Nginx works in real backend systems.

The project focuses on using Nginx as a reverse proxy, API gateway, rate limiter, and static file server in front of simple Python services. The goal is to understand why Nginx is used in production and how it fits into modern backend architectures.

---

## What This Project Demonstrates

By running this project, you will learn the following concepts:

- Reverse proxying using Nginx
- Path based request routing
- API gateway behavior
- Rate limiting at the edge
- Serving static files without backend involvement
- Clear separation between gateway and backend services

The backend services are intentionally simple so the focus remains on Nginx behavior.

---

## Architecture Overview

Client requests are handled by Nginx, which acts as a single entry point. Based on request paths, traffic is routed to the appropriate backend service.

Request flow:

Client -> Nginx -> Backend Services

---

## Project Structure

nginx_capabilities/
│
├── services/
│ ├── service_a/
│ │ └── app.py
│ ├── service_b/
│ │ └── app.py
│
├── nginx/
│ └── nginx.conf
│
├── static/
│ └── index.html
│
└── README.md

---

## Technologies Used

- Python
- FastAPI
- Poetry
- Nginx (Windows)

---

## How to Run the Project

### Step 1: Start Backend Services

Start Service A on port 8001:

Start Service B on port 8002:

---

### Step 2: Start Nginx

Ensure Nginx is installed and the nginx.conf file is correctly configured.

---

### Step 3: Test the Application

Open a browser and visit the following URLs:

- http://localhost/  
  Serves static HTML directly from Nginx

- http://localhost/api/a/  
  Routes request to Service A

- http://localhost/api/b/  
  Routes request to Service B

---

## Key Nginx Concepts Covered

### Reverse Proxy

Nginx forwards incoming requests to backend services using proxy_pass. Clients never communicate directly with backend servers.

### Path Based Routing

Requests are routed based on URL paths. This allows multiple services to run behind a single domain.

### Rate Limiting

Nginx limits requests per client IP before traffic reaches the backend, protecting services from abuse.

### Static File Serving

Static files are served directly by Nginx, improving performance and reducing backend load.

---

## Learning Outcomes

After completing this project, you should be able to:

- Explain how Nginx works as a reverse proxy
- Describe request flow in a microservice style architecture
- Configure basic Nginx routing and rate limiting
- Understand why Nginx is placed in front of backend services

---

## Purpose of This Project

Most tutorials explain what Nginx is but not why it is used.

This project focuses on:

- First principles learning
- Realistic backend patterns
- Minimal complexity

---

## Future Improvements

- Add load balancing using upstream blocks
- Enable response caching
- Add health checks
- Containerize using Docker
- Compare with Kubernetes Ingress

---

## Author

Achyuth Rayal  
Backend and AI Engineer

---

If this project helped you, consider starring the repository or forking it to experiment further.
