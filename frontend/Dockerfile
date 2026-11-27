FROM node:22-alpine AS deps
WORKDIR /app
COPY package*.json ./
RUN npm install --no-audit --no-fund
COPY . .
FROM deps AS test
RUN npm test
FROM test AS build
RUN npm run build
FROM nginx:1.27-alpine
RUN apk add --no-cache openssl && mkdir -p /etc/nginx/tls && openssl req -x509 -nodes -newkey rsa:2048 -days 30 -keyout /etc/nginx/tls/key -out /etc/nginx/tls/cert -subj "/CN=localhost" -addext "subjectAltName=DNS:localhost,IP:127.0.0.1"
COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY --from=build /app/dist /usr/share/nginx/html
