# gifts-recommendation-system

### Backend Settings

When installing the backend environment, make sure you are in the qss-official-backend-code directory. It is also recommended to use a Python virtual environment to run the project.

1. Install requirements.txt. 

```bash
pip install -r requirements.txt
```

2. Configure the following parameters in 'qss-official-backend-code/qsssite/settings.py'. Before this step, you should install  Redis and PostgreSQL:

```python
# Configure OPENAI_API_KEY, OPENAI_BASE_URL and OEPNAL_MODEL
OPENAI_API_KEY = "sk-xxxxx"
OPENAI_BASE_URL = "https://xxx"
OPENAI_MODEL = "chatgpt-4o-mini"

# Configure Database. In this project, you have to use PostgreSQL.
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'xxx',
        'USER': 'xxx',
        'PASSWORD': 'xxxxx',
        'HOST': 'x.x.x.x',
        'PORT': '5432'
    }
}

# Configure Redis.
REDIS_URL = "redis://default:xxx@x.x.x"
CACHES = {
    "default": {
        "BACKEND": "django_redis.cache.RedisCache",
        "LOCATION": REDIS_URL,
        "OPTIONS": {
            "CLIENT_CLASS": "django_redis.client.DefaultClient"
        },
        "KEY_PREFIX": "xxx",
    }
}
```

3. After configure, then you have to create the database and table. You have to create a table in PostgreSQL.

```postgresql
CREATE TABLE conversation_storage (
    id SERIAL PRIMARY KEY,
    conversation_id UUID NOT NULL UNIQUE,
    conversation_json JSONB NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
);
```

3. After the table created, then you can run the server.

```bash
python manage.py runserver
```

### Frontend Setting

When installing the frontend, make sure you have node and npm installed on your machine. And make sure you're in the qss-official-website-code directory.

1. First, install the project dependencies

```bash
npm install
```

2. Next, run the following command. From there, you can continue developing. Make sure your backend is up.

```bash
npm run dev
```

3. If you want to bundle the project, run the following command.

```bash
npm run build:prod
```

ß
