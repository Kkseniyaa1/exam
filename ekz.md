# Задание 1

## Условие

Класс `Matrix` описывает матрицу — прямоугольную таблицу чисел. Она хранится в атрибуте `rows` как список списков, например `[[1, 2], [3, 4]]`. В `__init__` проверяется, что все строки одинаковой длины; иначе выбрасывается `ValueError`. Метод `shape` возвращает размеры матрицы в виде пары `(число строк, число столбцов)`.

Метод `transpose()` возвращает новую матрицу, транспонированную относительно исходной. Исходная матрица при этом не меняется.

Метод `determinant()` возвращает определитель матрицы. Для матриц 1×1, 2×2 и 3×3 он считается по формуле. Для матриц большего размера выбрасывается `NotImplementedError`.

Класс `Matrix` поддерживает сложение через `+`. При сложении матриц одинакового размера получается новая матрица, каждый элемент которой — сумма соответствующих элементов слагаемых. Если размеры не совпадают, выбрасывается `ValueError`.

Класс `Matrix` поддерживает умножение через `@`. При умножении матрицы `A` размера `m×n` на матрицу `B` размера `n×k` получается матрица `C` размера `m×k`, где `C[i][j]` — сумма произведений `A[i][t] * B[t][j]` по всем `t` от `0` до `n-1`. Если число столбцов `A` не равно числу строк `B`, выбрасывается `ValueError`.

У класса есть метод `identity(n)` — он помечен как `@classmethod` и возвращает единичную матрицу `n×n`: на главной диагонали единицы, остальные элементы нули.

Объявите в этом же файле класс `SquareMatrix`, квадратную матрицу. Она создаётся так же, как обычная матрица, но в `__init__` дополнительно проверяется, что число строк равно числу столбцов; иначе выбрасывается `ValueError`. Каталог матриц должен принимать `SquareMatrix` так же, как обычную `Matrix`.

Добавьте `SquareMatrix` метод `power(exp)`. Он принимает целое неотрицательное число `exp` и возвращает новую квадратную матрицу, возведённую в степень `exp`. При `exp == 0` возвращается единичная матрица того же размера. При отрицательном `exp` выбрасывается `ValueError`. Возведение в степень должно использовать умножение матриц через `@`, то есть правило умножения лежит в `Matrix.__matmul__()`, и `SquareMatrix.power()` подчиняется ему. Тесты подменяют `Matrix.__matmul__()` другим правилом и проверяют, что `power()` использует именно его. Обычная `Matrix` метода `power()` не получает.

## Заготовка

class Matrix:
    def __init__(self, rows: list[list[int]]) -> None:
        self.rows = rows


# BEGIN (write your solution here)

# END


## Примеры вызовов и ожидаемого поведения

# --- Создание и shape ---
a = Matrix([[1, 2], [3, 4]])
a.shape                      # (2, 2)
b = Matrix([[1, 2, 3], [4, 5, 6]])
b.shape                      # (2, 3)

# --- Ошибка при создании ---
Matrix([[1, 2], [3]])        # ValueError: строки разной длины

# --- Сложение ---
a = Matrix([[1, 2], [3, 4]])
b = Matrix([[5, 6], [7, 8]])
(a + b).rows                 # [[6, 8], [10, 12]]
a + Matrix([[1, 2, 3]])      # ValueError: размеры не совпадают

# --- Умножение через @ ---
a = Matrix([[1, 2], [3, 4]])
b = Matrix([[5, 6], [7, 8]])
(a @ b).rows                 # [[19, 22], [43, 50]]
a @ Matrix([[1, 2, 3]])      # ValueError: число столбцов A != число строк B

# --- Транспонирование (исходная не меняется) ---
a = Matrix([[1, 2], [3, 4]])
t = a.transpose()
t.rows                       # [[1, 3], [2, 4]]
a.rows                       # [[1, 2], [3, 4]] — без изменений

# --- Определитель ---
Matrix([[5]]).determinant()                  # 5
Matrix([[1, 2], [3, 4]]).determinant()       # -2
Matrix([[1, 2, 3], [4, 5, 6], [7, 8, 10]]).determinant()   # -3
Matrix([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]).determinant()
# NotImplementedError

# --- Единичная матрица ---
Matrix.identity(1).rows      # [[1]]
Matrix.identity(2).rows      # [[1, 0], [0, 1]]
Matrix.identity(3).rows      # [[1, 0, 0], [0, 1, 0], [0, 0, 1]]

# --- SquareMatrix ---
s = SquareMatrix([[1, 1], [1, 0]])
s.shape                      # (2, 2)
SquareMatrix([[1, 2, 3], [4, 5, 6]])   # ValueError: не квадратная

# --- power ---
s = SquareMatrix([[1, 1], [1, 0]])
s.power(0).rows              # [[1, 0], [0, 1]]
s.power(1).rows              # [[1, 1], [1, 0]]
s.power(2).rows              # [[2, 1], [1, 1]]
s.power(3).rows              # [[3, 2], [2, 1]]
s.power(-1)                  # ValueError

# --- SquareMatrix принимается там, где Matrix ---
isinstance(s, Matrix)        # True


# Задание 2: CRUD для категорий(django)

Создайте приложение `categories`, зарегистрируйте его в `INSTALLED_APPS`.

## Модель

В `categories/models.py` создайте модель `Category`:

- `name` — `CharField(max_length=100)`, `unique=True`;
- `description` — `TextField(blank=True)`.

`__str__` возвращает `name`. Создайте и примените миграции. Зарегистрируйте модель в `admin.py`.

## Маршруты

`categories/urls.py` — именованные маршруты:

- `""` → `category_list`
- `"create/"` → `category_create`
- `"<int:pk>/"` → `category_detail`
- `"<int:pk>/edit/"` → `category_edit`
- `"<int:pk>/delete/"` → `category_delete`

В корневом `urls.py` подключите: `path("categories/", include("categories.urls"))`.

## Форма

`categories/forms.py` — `CategoryForm(ModelForm)` для `Category`, поля `name`, `description`.

## Вьюхи (`categories/views.py`)

- `category_list` — все категории в контекст `categories`, шаблон `categories/category_list.html`.
- `category_detail` — `get_object_or_404`, контекст `category`, шаблон `categories/category_detail.html`.
- `category_create` — GET: пустая форма; POST: валидация → сохранение → редирект на `category_detail`; невалидно → форма с ошибками. Шаблон `categories/category_form.html`.
- `category_edit` — то же с `instance=category`, редирект на `category_detail`.
- `category_delete` — GET: подтверждение (`categories/category_confirm_delete.html`); POST: удалить → редирект на `category_list`.

## Шаблоны (`templates/categories/`)

- `category_list.html` — список: `name` ссылкой на `{% url 'category_detail' c.pk %}`, `description`, ссылки edit/delete; `{% empty %}` с сообщением; ссылка «Добавить» на `{% url 'category_create' %}`.
- `category_detail.html` — `name`, `description`, ссылки edit/delete/«← К списку».
- `category_form.html` — `{% csrf_token %}`, `{{ form.as_p }}`, кнопка «Сохранить», «Отмена» на `category_list`.
- `category_confirm_delete.html` — подтверждение, `{% csrf_token %}`, кнопка «Удалить», «Отмена» на `category_detail`.
- В `navigation.html` добавьте ссылку на `{% url 'category_list' %}`.

## Примеры


GET  /categories/                 # 200, список; пусто → сообщение
GET  /categories/1/               # 200, детальная; 9999 → 404
GET  /categories/create/          # 200, пустая форма
POST /categories/create/  name="Новости"&description="..."   # 302 → /categories/<pk>/
POST /categories/create/  name=""                            # 200, ошибка формы
POST /categories/create/  name="Новости"                     # 200, ошибка unique
GET  /categories/1/edit/          # 200, форма заполнена
POST /categories/1/edit/  name="Новое"                       # 302 → /categories/1/
GET  /categories/1/delete/        # 200, подтверждение
POST /categories/1/delete/        # 302 → /categories/
```