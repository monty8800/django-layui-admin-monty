#!/bin/bash

# Wait for database
echo "Waiting for PostgreSQL..."
while ! nc -z $DB_HOST 5432; do
  sleep 0.1
done
echo "PostgreSQL started"

# Run migrations
python manage.py migrate

# Create superuser if it doesn't exist
python manage.py shell -c "
from django.contrib.auth import get_user_model
User = get_user_model()
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@example.com', 'admin123456')
    print('Superuser created: admin/admin123456')
"

# Collect static files
python manage.py collectstatic --noinput

# Start server
exec "$@"
