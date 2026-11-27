# Транслятор учебного конфигурационного языка — вариант 6

Python CLI-транслятор принимает программу из стандартного ввода, разбирает её специализированной грамматикой Lark, вычисляет compile-time константы и записывает результат в XML-файл, заданный аргументом командной строки. Внешние parser toolkits должны использоваться; Lark указан в `requirements.txt`.

## Поддерживаемый язык

- Числа: десятичные значения, соответствующие `[+-]?\d+\.\d+`.
- Имена: `[_a-zA-Z]+` (без цифр); используются как ключи словаря и имена констант.
- Словари: `dict(name = value, other = value)`, допускается вложенность и пустой словарь.
- Однострочные комментарии начинаются с `--`.
- Многострочные комментарии заключаются между `#[` и `]#`.
- Compile-time константы: `var name value;`. Повторное объявление запрещено; константа доступна только после объявления.
- Константные выражения обрамляются `$...$`; приоритеты стандартные: `*` и `/` выше `+` и `-`, операции слева направо.
- Поддерживаются функции `abs(value)` и `pow(base, exponent)` внутри выражений.
- Обнаруживаются синтаксические ошибки с номером строки, дубли ключей, неизвестные константы и деление на ноль.

### Пример

```text
var port 8000.0;
dict(server = dict(port = $port + 80.0$, timeout = $pow(2.0, 4.0)$))
```

## XML-сериализация

Корневой элемент — `<configuration>`. Каждое верхнеуровневое значение становится `<value>`. Число представлено как `<number>`, словарь — как `<dict>`, его поля — как `<entry name="...">`; вложенность сохраняется. XML сериализуется стандартным `xml.etree.ElementTree`.

## Установка

Требуется Python 3.10+ и пакет Lark.

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
```

Если политика PowerShell запрещает активацию окружения, установи пакеты через:

```powershell
.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Запуск и параметры

Единственная настройка CLI — обязательный путь к XML файлу вывода: `-o PATH` или `--output PATH`. Входная DSL-программа читается из stdin. Сообщения об ошибках идут в stderr, ненулевой код завершения сигнализирует о неудаче.

PowerShell:

```powershell
Get-Content -Raw .\examples\network.dsl | .\run.bat --output .\network.xml
Get-Content -Raw .\examples\school.dsl | .\run.bat -o .\school.xml
```

В Linux/macOS:

```sh
./run.sh --output network.xml < examples/network.dsl
```

Либо явно запусти модуль в активированном venv:

```sh
python src/main.py --output network.xml < examples/network.dsl
```

## Тесты

```powershell
py -m unittest discover -s tests -v
```

Тесты охватывают все языковые конструкции и возможные вложенности, ошибки синтаксиса и вычислений, XML-структуру, CLI и два примера из разных областей.

## Примеры из предметных областей

- `examples/network.dsl` — настройки сетевого сервиса и таймаутов.
- `examples/school.dsl` — параметры школьной информационной системы и расписания.

Подробная грамматика Lark находится в `src/config_language.lark`; evaluator/parser — в `src/parser.py`; CLI — в `src/main.py`; XML-вывод — в `src/xml_writer.py`.
