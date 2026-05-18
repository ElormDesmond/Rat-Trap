# Deployment Guide: Rat-Trap

## Prerequisites
- Linux Server (Ubuntu/Debian recommended)
- Python 3.10+
- Go 1.20+
- Nginx (optional, for reverse proxy)

## Step 1: Clone and Setup
```bash
git clone <repo_url> Rat-Trap
cd Rat-Trap
make setup
```

## Step 2: Build the Server
```bash
make build
```

## Step 3: Configure Baits
Edit `orchestrator/config_manager.py` to add or remove paths you want to tarpit.

## Step 4: Run
```bash
make run
```

## Step 5: Reverse Proxy Integration (Nginx)
To route traffic from your main web server to the tarpit, add a location block to your Nginx config:

```nginx
location /media/customer_address/ {
    proxy_pass http://localhost:8080;
    proxy_set_header Host $host;
    proxy_set_header X-Real-IP $remote_addr;
}

location /wp-login.php {
    proxy_pass http://localhost:8080;
    proxy_set_header Host $host;
    proxy_set_header X-Real-IP $remote_addr;
}
```

This will transparently "trap" any scanner attempting to access these paths on your main site.
