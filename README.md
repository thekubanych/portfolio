# TheKubanych Portfolio — Backend

Django REST API для портфолио с 4 функциями:
- 📋 API для проектов и навыков
- 💬 Форма контакта (уведомления в Telegram + Email)
- 👁 Счётчик просмотров
- 🔧 Админ панель

---

## Быстрый старт

### 1. Установи зависимости
```bash
pip install -r requirements.txt
```

### 2. Настрой .env
```bash
cp .env.example .env
# Открой .env и заполни свои данные
```

### 3. Примени миграции
```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Заполни базу начальными данными
```bash
python manage.py seed_data
```

### 5. Создай суперпользователя (для админки)
```bash
python manage.py createsuperuser
```

### 6. Запусти сервер
```bash
python manage.py runserver
```

---

## API эндпоинты

| Метод | URL | Описание |
|-------|-----|----------|
| GET | `/api/skills/` | Список навыков |
| GET | `/api/projects/` | Список проектов |
| GET | `/api/projects/<id>/` | Детали проекта |
| POST | `/api/contact/` | Отправить сообщение |
| GET | `/api/stats/` | Статистика просмотров |

### Пример: отправить сообщение
```bash
curl -X POST http://localhost:8000/api/contact/ \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Иван",
    "email": "ivan@example.com",
    "subject": "Хочу работать вместе",
    "message": "Привет! Видел твоё портфолио..."
  }'
```

---

## Админ панель
Открой: http://localhost:8000/admin/

Можно:
- ✏️ Редактировать проекты и навыки
- 📬 Читать входящие сообщения
- 📊 Смотреть статистику просмотров

---

## Подключение к фронтенду (portfolio v3)

Добавь в конец `index.html` перед `</script>`:

```javascript
const API = 'http://localhost:8000/api';

// Загружаем проекты из API
fetch(`${API}/projects/`)
  .then(r => r.json())
  .then(projects => {
    // обновляем карточки проектов
    console.log('Проекты:', projects);
  });

// Загружаем навыки из API
fetch(`${API}/skills/`)
  .then(r => r.json())
  .then(skills => {
    console.log('Навыки:', skills);
  });

// Форма контакта — отправка
document.querySelector('.contact-form')?.addEventListener('submit', async (e) => {
  e.preventDefault();
  const data = Object.fromEntries(new FormData(e.target));
  const res = await fetch(`${API}/contact/`, {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify(data)
  });
  const result = await res.json();
  alert(result.message);
});
```

---

## Telegram уведомления

1. Напиши @BotFather в Telegram → `/newbot`
2. Скопируй токен в `.env` → `TELEGRAM_BOT_TOKEN`
3. Напиши своему боту любое сообщение
4. Открой: `https://api.telegram.org/bot<TOKEN>/getUpdates`
5. Скопируй `chat.id` → `TELEGRAM_CHAT_ID` в `.env`

Теперь каждое сообщение с портфолио придёт тебе в Telegram! 🚀
