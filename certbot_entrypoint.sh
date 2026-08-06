#!/bin/sh

set -e

DOMAIN="${DOMAIN_NAME:-greenleaf01.ru}"
EMAIL="${ADMIN_EMAIL:-24greenleaf@inbox.ru}"
CERT_PATH="/etc/letsencrypt/live/$DOMAIN/fullchain.pem"

# Wait for Nginx to start
echo "Waiting 10 seconds for Nginx to start..."
sleep 10


echo "Nginx is up. Checking certificate status..."
if [ -f "$CERT_PATH" ]; then
    ISSUER=$(openssl x509 -in "$CERT_PATH" -noout -issuer)
    echo "Found certificate with issuer: $ISSUER"
else
    echo "Certificate file not found at $CERT_PATH"
fi

# Check if certificate is missing or dummy (contains "localhost" or "Internet Widgits")
if [ ! -f "$CERT_PATH" ] || echo "$ISSUER" | grep -qiE "localhost|Internet Widgits|Untrusted"; then
    echo "Current certificate for $DOMAIN is missing or dummy. Requesting real certificate..."
    
    # CRITICAL: If it's a dummy, we MUST remove the directory so certbot can create its own structure (links)
    if [ -d "/etc/letsencrypt/live/$DOMAIN" ]; then
        echo "Removing dummy directory /etc/letsencrypt/live/$DOMAIN to allow clean certbot install..."
        rm -rf "/etc/letsencrypt/live/$DOMAIN"
        rm -rf "/etc/letsencrypt/archive/$DOMAIN"
    fi

    echo "Attempting to obtain certificate for $DOMAIN and www.$DOMAIN..."
    # ... rest of the certbot command ...
    certbot certonly --webroot -w /var/www/certbot \
        --email "$EMAIL" --agree-tos --no-eff-email \
        -d "$DOMAIN" -d "www.$DOMAIN" \
        --non-interactive \
        --force-renewal || {
            echo "FAILED to get cert for both. Attempting to get cert ONLY for $DOMAIN..."
            certbot certonly --webroot -w /var/www/certbot \
                --email "$EMAIL" --agree-tos --no-eff-email \
                -d "$DOMAIN" \
                --non-interactive \
                --force-renewal
        }
    
    if [ -f "$CERT_PATH" ]; then
        echo "Certificates obtained successfully!"
        echo "Reloading Nginx..."
        touch /var/www/certbot/reload_nginx
    else
        echo "CRITICAL ERROR: Could not obtain real certificates."
    fi
else
    echo "Valid (non-dummy) certificates for $DOMAIN found."
fi




# Renewal loop
while :; do
    certbot renew --webroot -w /var/www/certbot
    if [ -f /var/www/certbot/reload_nginx ]; then
        rm /var/www/certbot/reload_nginx
    fi
    sleep 12h & wait $!
done
