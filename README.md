# Учебный конфигурационный язык — вариант 6

Python-проект для разбора и трансляции учебного конфигурационного языка в XML. Для синтаксического разбора применяется специализированный toolkit Lark.

## Этап 1

Начальная версия разбирает десятичные числа и вложенные словари `dict(...)` и преобразует их в Python-значения.

## Установка и проверки

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
py -m unittest discover -s tests -v
```

Требуется Python 3.10+.
