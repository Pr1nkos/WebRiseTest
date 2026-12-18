**Документация**
[Apidog](https://app.apidog.com)

**Настройка**
Скопируйте `.env.example` в `.env` и задайте `DB_PASSWORD` (используется и приложением, и docker-compose).

**Запуск**
1. Через IDE - запуск класса ```WebRiseTestApplication```
2. Запуск jar - 
   ```java -jar build/libs/WebRiseTest.jar```
3. Через Docker-compose
   ```docker-compose up```

**Требования**
```JDK 17```
```Docker```

## Локальный запуск и сеть

Spring Boot по умолчанию слушает 127.0.0.1. Compose публикует порты приложения и PostgreSQL только на 127.0.0.1 хоста. Внутри сети Compose приложение доступно другим контейнерам. Для работы с реальными данными сначала ограничьте доступ к API пользователей и подписок. Не публикуйте демо через внешний прокси без контроля доступа.

Проверка настроек в отдельном окружении Python 3.9+ из корня репозитория:

```sh
python -m pip install PyYAML
python -m unittest discover -s tests
```
