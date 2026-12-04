# UltraBot

Одно Python-приложение запускает до десяти Telegram-ботов через long polling. Каждый бот отправляет исходный текст и четыре кнопки в ответ на `/start` и другие сообщения.

## Токены

Перевыпусти токены через `@BotFather`. Заполни переменные для ботов, которых нужно запустить. Пустые переменные можно оставить для поэтапного переезда.

| Исходный репозиторий | Первый бот | Второй бот |
| --- | --- | --- |
| `ultrabot` | `BOT_TOKEN_01` | `BOT_TOKEN_02` |
| `ultrabot2` | `BOT_TOKEN_03` | `BOT_TOKEN_04` |
| `ultrabot3` | `BOT_TOKEN_05` | `BOT_TOKEN_06` |
| `ultrabot4` | `BOT_TOKEN_07` | `BOT_TOKEN_08` |
| `ultrabot5` | `BOT_TOKEN_09` | `BOT_TOKEN_10` |

## Деплой на Altare

[![Deploy on Altare](https://deploy.altare.gg/gpt08223-dot/ultrabot-all.svg)](https://deploy.altare.gg/gpt08223-dot/ultrabot-all)

1. Открой кнопку **Deploy on Altare** или выбери репозиторий `gpt08223-dot/ultrabot-all` в **Apps → New app**. Укажи ветку `main` и Python 3.12.
2. Проверь команды в **Build and run**.

   | Поле | Значение |
   | --- | --- |
   | Install command | `pip install -r requirements.txt` |
   | Start command | `python -u main.py` |

3. Останови старые инстансы на Render для ботов, которых переносишь. У каждого бота должен быть только один процесс polling.
4. В **Deployments → Settings → Variables** добавь новые токены для Production и сохрани настройки. Altare перезапустит приложение. Проверь `/start` у каждого перенесённого бота. В **Health and caching** можно указать `/health`.

[Документация Altare](https://docs.altare.gg/apps)

## Локальный запуск

Нужен Python 3.11 или новее. Сделай копию `.env.example` с именем `.env` и заполни её новыми токенами. Запусти из папки проекта:

```shell
python -m pip install -r requirements.txt
python -u main.py
```

Проверка процесса доступна по `/health` на порту `PORT`. Локально по умолчанию используется порт `10000`.
