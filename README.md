# Orbit Calc
Учебный калькулятор на Python и Tkinter на основе calculator-main.
Работа выполнена индивидуально. Арифметика, научные функции и интерфейс распределены между тремя условными авторами Git.

## Операции
Сложение, вычитание, умножение, деление и остаток.
Синус и косинус в градусах, степень, корень, floor и ceil.

## Запуск
Python 3.10+ с Tk. Из корня проекта выполните `python3 main.py`.
Функции открывают скобку, закройте её кнопкой ). Enter вычисляет результат,
Esc очищает ввод, двойной щелчок по строке истории возвращает выражение.
M+ и M- меняют память на значение выражения, MR вставляет его из памяти, MC обнуляет регистр.

## История разработки
Ветки arithmetic и science изменили одну строку README. При слиянии сохранены оба описания.
Ветка interface добавила обработку ввода, память и окно приложения.

## Тестирование
Запустите `python3 -m unittest discover -v`. Для тестов интерфейса нужен графический сеанс с Tk.
Для проверки покрытия установите coverage и выполните
`python3 -m coverage run --source=calculator -m unittest discover`, затем `python3 -m coverage report`.

## Сборка для macOS на Apple Silicon
Проверено на Python 3.10.11 с Tk 8.6. Нужны инструменты Apple Command Line Tools.

    python3 -m venv .venv
    source .venv/bin/activate
    python3 -m pip install pyinstaller==6.22.3
    bash packaging/build.sh

Готовый пакет — dist/OrbitCalc-1.0.0-arm64.pkg. Установщик помещает OrbitCalc.app в /Applications.
Приложение имеет локальную подпись ad hoc. У пакета нет подписи Developer ID и нотариального заверения Apple.
Проверить содержимое без установки можно в новой папке из корня проекта.

    pkgutil --expand-full dist/OrbitCalc-1.0.0-arm64.pkg check
    codesign --verify --deep --strict check/Payload/OrbitCalc.app
    check/Payload/OrbitCalc.app/Contents/MacOS/OrbitCalc --self-test

Ожидаемый результат — sin(30)+2^3 = 8.5.
