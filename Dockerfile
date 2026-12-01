FROM python:3.13.2-alpine3.21

WORKDIR /app

# dependências de serviçoes e bibliotecas
RUN pip install Flask mysql-connector-python \
      Flask-JWT-Extended pydantic flask_pydantic \
      bleach flask_limiter bcrypt

COPY . .

EXPOSE 3000

CMD ["python", "app.py"]
