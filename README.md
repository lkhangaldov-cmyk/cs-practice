# Продолжительность жизни в 142 странах

Автор проекта — [lkhangaldov-cmyk](https://github.com/lkhangaldov-cmyk). Подготовлено с помощью ChatGPT.

**Вопрос.** На каком континенте сильнее всего выросла средняя ожидаемая продолжительность жизни с 1952 по 2007 год? Он же лидировал в 2007 году?

![Динамика по континентам](charts/trend.png)

[Данные](data/source.csv) — учебная выборка [Gapminder](https://jennybc.github.io/gapminder/reference/gapminder.html) из [Plotly](https://github.com/plotly/plotly.py/tree/main/packages/python/plotly/plotly/package_data/datasets). CSV распакован из gapminder.csv.gz без изменения строк. Одна строка — страна в один год. 142 страны × 12 лет наблюдения с интервалом пять лет. В расчётах используются country для идентификации страны, continent для группировки, year, lifeExp (ожидаемая продолжительность жизни при рождении), pop (человек), gdpPercap (ВВП на человека в долларах США с поправкой на инфляцию).

**Ответ.** Азия прибавила 24,41 года. Самое высокое среднее в 2007 году у Океании — 80,72 года. Страны имеют равный вес. [Методика и ограничения](report.md).

## Дашборд в Yandex DataLens

[Открыть интерактивный дашборд](https://datalens.yandex/8qpz4o18oy5yr?_share_link=public)

![Дашборд Gapminder в Yandex DataLens](dashboard/dashboard.png)

## Запуск в Windows PowerShell

Для запуска нужен Python 3.10 или новее. В корне проекта создайте виртуальное окружение и установите зависимости. Если Python доступен через команду `python`, замените `py` в первой строке на `python`.

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
```

Для каждого запуска выполните следующие команды. Активировать окружение не требуется.

```powershell
$env:MPLCONFIGDIR = (Join-Path $PWD '.mpl')
.\.venv\Scripts\python.exe src\analysis.py
```

Проверено на Windows с Python 3.12.10, NumPy 2.5.5 и Matplotlib 3.11.2. После установки интернет для анализа не нужен. При успехе в терминале видны 1704 строки данных и среднее 59.47. Графики сохраняются без открытия окон.

- [Загрузка CSV](src/load_data.py), [расчёты](src/analysis.py), [построение графиков](src/charts.py).
- [Ответы](results/answers.txt), [динамика](charts/trend.png), [прирост](charts/growth.png), [распределение](charts/hist.png), [связь с ВВП](charts/scatter.png) обновляются при запуске.
