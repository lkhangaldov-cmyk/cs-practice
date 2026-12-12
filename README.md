# Продолжительность жизни в 142 странах

Автор проекта — [lkhangaldov-cmyk](https://github.com/lkhangaldov-cmyk). Подготовлено с помощью ChatGPT.

**Вопрос.** На каком континенте сильнее всего выросла средняя ожидаемая продолжительность жизни с 1952 по 2007 год? Он же лидировал в 2007 году?

![Динамика по континентам](charts/trend.png)

[Данные](data/source.csv) — учебная выборка [Gapminder](https://jennybc.github.io/gapminder/reference/gapminder.html) из [Plotly](https://github.com/plotly/plotly.py/tree/main/packages/python/plotly/plotly/package_data/datasets). CSV распакован из gapminder.csv.gz без изменения строк. Одна строка — страна в один год. 142 страны × 12 лет наблюдения с интервалом пять лет. В расчётах используются country для идентификации страны, continent для группировки, year, lifeExp (ожидаемая продолжительность жизни при рождении), pop (человек), gdpPercap (ВВП на человека в долларах США с поправкой на инфляцию).

## Запуск

Распакуй архив, открой папку project в VS Code и выполни в терминале с Python 3.10+:

```bash
python -m pip install -r requirements.txt
python src/analysis.py
```

В Windows вместо python можно использовать py в обеих командах. После установки интернет для анализа не нужен.

- [Загрузка CSV](src/load_data.py), [расчёты](src/analysis.py), [построение графиков](src/charts.py).
- [Ответы](results/answers.txt) и [четыре графика](charts/) обновляются при запуске.
- [Выводы](report.md) и [подготовка к защите](defense.md).
- Дашборд пока не опубликован. [Настройка DataLens](dashboard/README.md). Публичная ссылка и снимок после публикации будут в dashboard/.
