# FastAPI Advertisements Service

Запуск (локально с Docker Compose):

```bash
docker-compose up --build
```

После запуска доступно:
- Swagger UI: http://localhost:8000/docs
- OpenAPI JSON: http://localhost:8000/openapi.json

Endpoints:
- POST /advertisement
- GET /advertisement
- GET /advertisement/{id}
- PATCH /advertisement/{id}
- DELETE /advertisement/{id}

Поля объявления: title, description, price, author, created_at