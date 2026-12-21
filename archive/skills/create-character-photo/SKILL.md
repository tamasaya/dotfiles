---
name: create-character-photo
description: Создать промпт для фото/арт-референса персонажа по образцу листа из трёх ракурсов. Сначала собрать все данные о герое, пропустить можно — додумывается автоматически.
metadata:
  opencode/autoinvoke: false
---

# Создание фото персонажа

Этот скилл создаёт готовый промпт для генерации профессионального персонажного листа из трёх ракурсов (фронтальная 3/4, спина, крупный портрет) в стиле аниме.

## Когда использовать

Пользователь просит:
- создать фото/арт персонажа
- «сделай карточку героя», «создай референс персонажа»
- подготовить промпт для генерации портрета или листа персонажа

## Пошаговый процесс

### Шаг 1. Сбор информации

Спроси у пользователя или вычисли следующие параметры. Если пользователь сказал «пропуск» — придумывай сам.

**Основное:**
- Имя персонажа (или описательная метка)
- Возраст, пол, рост, вес, телосложение
- Происхождение/этнос (если важно для черт лица)
- Роль/профессия/контекст (от неё зависят детали одежды, posture, accessory)

**Детали лица:**
- Форма лица (овал, круг, угловатая, прямоугольная)
- Цвет глаз, их размер и особенность (тяжёлые веки, тени и т.д.)
- Брови (густота, форма, цвет)
- Нос, губы, челюсть, подбородок
- Родинки, веснушки, шрамы, особенности кожи
- Знаки старения (морщины, складки) — для взрослых персонажей

**Волосы:**
- Цвет (основной и highlights)
- Длина и стиль (короткие/длинные, прямые/кудрявые, выбритые зоны)
- Объём и текстура
- Прическа (свободная, собранная, с чёлкой, без)
- Особые детали (чёлка набок, торчащие пряди, залысины)

**Одежда:**
- Что надето (по слоям если нужно)
- Цвета (основной и акценты)
- Материал (ткань, кожа, металл)
- Посадка (свободная, облегающая, oversized)
- Accessory (украшения, очки, шлем — или «нет»)

**Состояние/настроение:**
- Выражение лица (нейтральное, улыбка, серьёзное, уставшее)
- Осанка (прямая, сутулая, расслабленная)
- Состояние тела (здоровый, уставший, повреждённый, зомбифицированный)

**Артовый стиль:**
- Референс (какой стиль аниме — seinen, shonen, seinen horror)
- Уровень детализации
- Цветовая палитра (muted, vibrant, dark)

### Шаг 2. Анализ референсов

Если пользователь дал файл-референс или ссылку — изучи его перед созданием промпта:
- Силиэт и пропорции
- Цветовую схему
- Уровень детализации и shading
- Особые элементы (маски, повреждения, unusual features)

### Шаг 3. Сборка промпта

Создай промпт по этой структуре:

```
Create a professional anime character reference sheet featuring the exact same [CHARACTER_NAME/DESCRIPTION] in three different views, arranged horizontally on a clean, light neutral gray background.

LEFT — Full-body three-quarter front view, [POSTURE DESCRIPTION], entire body visible from head to [FEET/TOES].

CENTER — Full-body back view, [WHAT TO SHOW FROM BACK], showing [SPECIFIC DETAILS].

RIGHT — Large detailed close-up portrait of [WHICH PART OF FACE], showing [FACIAL FEATURES], [HAIR], [SKIN DETAILS] in great detail.

[IF ZOMBIE/INJURED]: REFERENCE INSTRUCTIONS section

CHARACTER DESCRIPTION:
[PARAGRAPH WITH ALL PHYSICAL ATTRIBUTES]

FACE:
[DETAILED FACIAL FEATURES]

HAIRSTYLE/HAIR:
[DETAILED HAIR DESCRIPTION]

CLOTHING:
[DETAILED CLOTHING DESCRIPTION]

[IF APPLICABLE]: ACCESSORIES:
[JEWELRY, EQUIPMENT, ETC.]

[IF APPLICABLE]: DAMAGE/INJURY:
[DESCRIBE ANY DAMAGE]

BEHAVIOR/PERSONALITY:
[SUBTLE CHARACTER NOTES]

ART STYLE:
[ANIME STYLE SPECIFICATION]

Maintain exactly the same [CONSISTENCY CHECKLIST] across all three views. Consistent character design. Clean composition with sufficient spacing between each view. Exactly three views of the same character. No text, no labels, no additional characters, no scenery, no props.
```

### Шаг 4. Критические детали

**Обязательно включи:**
- Точные пропорции (вес/рост если даны, или описание телосложения)
- Цвет глаз и их особенности
- Цвет и стиль волос с highlights
- Форма лица и челюсти
- Одежда с цветами и материалом
- Posture/осанка
- Art style с уровнем детализации

**Для достоверности:**
- Конкретные детали (cowlick, wrinkles, scars, freckles)
- Возрастные изменения (для взрослых)
- Профессиональные/контекстные детали (если есть профессия)
- Состояние кожи (smooth, weathered, diseased)

### Шаг 5. Проверка

Перед выдачей проверь:
- ✓ Все три вида описаны чётко
- ✓ Лицо детализировано достаточно для портрета
- ✓ Волосы описаны со всех сторон
- ✓ Одежда имеет цвета и материал
- ✓ Пропорции тела указаны
- ✓ Состояние/настроение отражено
- ✓ Стиль аниме указан
- ✓ Нет противоречий между разделами
- ✓ Consistency checklist в конце полный

### Шаг 6. Финальный промпт

Выдай готовый промпт в блоке кода для удобного копирования.

## Особые случаи

### Живой персонаж
- Обычный человек, без повреждений
- Акцент на personality через expression и posture
- Clothing reflects lifestyle/context

### Зомби/Инфицированный
- Добавь секцию DAMAGE/INJURY
- Опиши состояние кожи (deteriorated, discolored, veins)
- Укажи asymmetric damage (one foot bare, one boot on)
- Posture должен быть ненормальный (tilted head, hunched)
- Глаза как focal point (cloudy, lifeless)

### Ребёнок/Подросток
- Укажи точный возраст
- Опиши youthful features (smooth skin, no wrinkles)
- Hair может быть messier/un-styled
- Clothing casual/comfortable

### Персонаж с травмой/особенностью
- Выдели это в отдельную секцию
- Укажи, видна ли она в all three views
- Если да — опиши как выглядит спереди, сзади, в портрете

## Формат ответа

1. Если нужна информация — задай вопросы списком
2. Покажи собранные данные для подтверждения
3. Выдай финальный промпт в ``` блоке
4. Кратко объясни ключевые решения

Для получения референса стиля, образца и разбора фото см. [примеры](references/examples/). Результат — текст для художника или генератора. Изображения не отправляй на генерацию.
