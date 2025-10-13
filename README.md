# FastApiExample

Proyecto sencillo para ejemplificar el uso de Fast api con la arquitectura basada en servicios

## instalar el entorno virtual con python o pyenv

### python -m

```bash
python -m venv venv
```

### pyenv

```bash
pyenv virtualenv 3.9.1 fastapi-example
pyenv activate fastapi-example
```

## instalar las librerías necerias dentro del archivo requirements.txt

```bash
pip install -r requirements.txt
```

## correr el proyecto

```bash
uvicorn src.main:app --reload
```

## flujo al llamar un endpoint

1. El endpoint router del archivo src/api/routes.py recibe la petición
2. El endpoint mediante dependency injection llama al servicio correspondiente en src/services
3. El servicio realiza la lógica de negocio y llama al repositorio en src/repositories
4. El repositorio realiza la interacción con la base de datos y retorna los datos al servicio
5. El servicio procesa los datos y los retorna al endpoint
6. El endpoint retorna la respuesta al cliente

## estructura del proyecto

```plaintext
.
├── src
│   ├── api
│   │   ├── v1
│   │   │   ├── routers
│   │   │   │   └── movies.py
│   │   │   │   └── oauth2.py
│   │   │   │   └── __init__.py
│   │   │   ├── schemas
│   │   │   │   └── movie.py
│   │   │   │   └── user.py
│   │   │   │   └── __init__.py
│   │   │   ├── services
│   │   │   │   └── movie_service.py
│   │   │   │   └── user_service.py
│   │   │   │   └── __init__.py
│   │   │   └── __init__.py
│   │   ├── v2
│   │   │   ├── ...
│   │   └── __init__.py
│   ├── config
│   │   └── settings.py
│   ├── events
│   │   └── lifespan.py
│   ├── middlewares
│   │   └── custom_middleware.py
│   ├── models
│   │   └── movie.py
│   │   └── user.py
│   │   └── __init__.py
│   ├── repositories
│   │   └── movie_repository.py
│   │   └── user_repository.py
│   │   └── __init__.py
│   ├── utils
│   │   └── helpers.py
│   │   └── __init__.py
│   ├── main.py
│   └── .env
```
