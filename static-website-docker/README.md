# Static Website in Docker

A simple HTML/CSS portfolio landing page, containerized and served with Nginx.

## Project Structure

```
static-website-docker/
├── Dockerfile
├── index.html
├── style.css
└── README.md
```

## Skills Demonstrated

- Docker image building
- Nginx as a static file server
- Port mapping between host and container

## Getting Started

### 1. Build the Docker image

```bash
docker build -t static-website .
```

### 2. Run the container

```bash
docker run -d -p 8080:80 --name my-portfolio static-website
```

This maps port `8080` on your machine to port `80` inside the container,
where Nginx is listening.

### 3. View the site

Open your browser to:

```
http://localhost:8080
```

### 4. Stop and remove the container

```bash
docker stop my-portfolio
docker rm my-portfolio
```

## How It Works

- The `Dockerfile` starts from the lightweight `nginx:alpine` base image.
- The default Nginx welcome page is removed.
- `index.html` and `style.css` are copied into Nginx's default web root
  (`/usr/share/nginx/html`).
- Port `80` is exposed, and Nginx runs in the foreground so the container
  stays alive.

## Customizing

Edit `index.html` and `style.css` to personalize the portfolio content,
then rebuild the image with `docker build -t static-website .` to see
your changes.