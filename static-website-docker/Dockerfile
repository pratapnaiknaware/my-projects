# Use the official lightweight Nginx image
FROM nginx:alpine

# Remove the default Nginx welcome page
RUN rm -rf /usr/share/nginx/html/*

# Copy our static site into Nginx's default serving directory
COPY index.html /usr/share/nginx/html/
COPY style.css /usr/share/nginx/html/

# Nginx listens on port 80 by default
EXPOSE 80

# Default Nginx CMD already starts the server in the foreground
CMD ["nginx", "-g", "daemon off;"]