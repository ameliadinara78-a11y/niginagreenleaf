#!/bin/sh

# Wait for database if needed (optional but good practice)
# echo "Waiting for postgres..."
# while ! nc -z $DB_HOST 5432; do
#   sleep 0.1
# done
# echo "PostgreSQL started"

# Run migrations
echo "Applying database migrations..."
python manage.py migrate --noinput

# Collect static files
echo "Collecting static files..."
python manage.py collectstatic --noinput

# Execute the passed command
exec "$@"
