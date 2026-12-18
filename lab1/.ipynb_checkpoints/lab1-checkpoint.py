# %% [markdown]
# ### ✅ Задание 1. Приветствие
# Создал ячейку кода и вывел строку `Привет, Google Colab!`.
# %%
# Привет, Google Colab
# %% [markdown]
# ### ✅ Задание 2. Операции с переменными
# Создал две переменные `a = 5` и `b = 10`. Вывел их сумму, разность и произведение.
# %%
a = 5
b = 10
print(f"Сумма: {sum([a, b])}, разность: {a - b}, произведение: {} ")

# %% [markdown]
# ### ✅ Задание 3. Markdown-заголовок
# Добавил текстовую ячейку с заголовком уровня 2 (##) и написал в ней 'Моя первая лабораторная'.
# %% [markdown]
# ## Моя первая лабораторная
# %% [markdown]
# ### ✅ Задание 4. Установка и импорт библиотеки
# Установил и импортировал библиотеку `numpy`. Проверил её версию.
# %%
import numpy as np
print(np.__version__)
# %% [markdown]
# ### ✅ Задание 5. Генерация и отображение массива
# С помощью `numpy` создал массив из 50 случайных чисел от 0 до 1 и вывел его.
# %%
rng = np.random.default_rng()
arr = rng.integers(low=0, high=2, size=50)
print(arr)
# %% [markdown]
# ### ✅ Задание 6. График функции
# Построил график функции `y = cos(x)` для `x` от 0 до 10.
# %%
import numpy as np
import matplotlib.pyplot as plt
x = np.linspace(0, 10, 100)
y = np.cos(x)
plt.plot(x, y)
plt.title("График функции y = cos(x)")
plt.grid(True)
plt.show()
# %% [markdown]
# ### ✅ Задание 7. Загрузка файла
# Загрузил `.csv` файл через `read_csv` и отобразил первые 5 строк с помощью `pandas`.
# %%
import pandas as pd
df = pd.read_csv('data.csv', sep=",")
df.head()
# %% [markdown]
# ### ✅ Задание 8. Работа с DataFrame
# Создал DataFrame из словаря:
# ```python
# data = {'Город': ['Москва', 'Казань', 'Томск'], 'Население': [12500000, 1200000, 500000]}
# ```
# Вывел его и построил столбчатую диаграмму численности населения.
# %%
import matplotlib.pyplot as plt
data = {'Город': ['Москва', 'Казань', 'Томск'], 'Население': [12500000, 1200000, 500000]}
df = pd.DataFrame(data)
df.plot(kind='bar', x='Город', y='Население')
plt.title("Население городов")
plt.show()
# %% [markdown]
# ### ✅ Задание 9. Проверка GPU
# Проверил, доступна ли видеокарта GPU в текущей среде.
# %%
import torch
torch.cuda.is_available()
# %% [markdown]
# ### ✅ Задание 10. Сохранение и скачивание
# Сохранил DataFrame из предыдущего задания в файл `cities.csv`
# %%
df.to_csv('cities.csv', index=False)
