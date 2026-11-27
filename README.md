# Учебный конфигурационный язык — вариант 6

Python-проект для разбора и трансляции учебного конфигурационного языка в XML. Для синтаксического разбора применяется специализированный toolkit Lark.

## Этап 1

Транслятор читает исходный код из стандартного ввода и сохраняет XML в путь, переданный через `-o/--output`. Поддерживаются десятичные числа, вложенные словари `dict(...)`, комментарии `-- ...` и `#[ ... ]#`, compile-time объявления `var name value;` и выражения `$...$` с операциями `+`, `-`, `*`, `/`, `abs()` и `pow()`. Синтаксические ошибки содержат номер строки и контекст.

## Установка и проверки

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
py -m unittest discover -s tests -v
```

Требуется Python 3.10+.

## Использование

```powershell
Get-Content .\examples\network.dsl | .\run.bat --output .\network.xml
python -m unittest discover -s tests -v
```
