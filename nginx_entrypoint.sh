#!/bin/sh

set -e

DOMAIN="${DOMAIN_NAME:-greenleaf01.ru}"
CERT_DIR="/etc/letsencrypt/live/$DOMAIN"
PRIVKEY="$CERT_DIR/privkey.pem"
FULLCHAIN="$CERT_DIR/fullchain.pem"

if [ ! -f "$FULLCHAIN" ]; then
    echo "SSL Certificate not found. Generating a temporary self-signed certificate for $DOMAIN..."
    mkdir -p "$CERT_DIR"
    openssl req -x509 -nodes -newkey rsa:2048 \
        -keyout "$PRIVKEY" -out "$FULLCHAIN" \
        -days 1 -subj "/CN=localhost"
    echo "Temporary certificate generated."
else
    echo "SSL Certificate already exists. Skipping dummy certificate generation."
fi

# Background process to watch for certificate changes and reload nginx
(
    while true; do
        if [ -f /var/www/certbot/reload_nginx ]; then
            echo "Reload signal received. Reloading Nginx..."
            nginx -s reload
            rm /var/www/certbot/reload_nginx
        fi
        sleep 10
    done
) &

# Let nginx start normally
exec nginx -g "daemon off;"

