# Кредитный калькулятор

[![Tests](https://github.com/vladsu-dev/credit-calculator/actions/workflows/tests.yml/badge.svg)](https://github.com/vladsu-dev/credit-calculator/actions/workflows/tests.yml)

Учебный проект курса **«Основы Python с практическими проектами»** на Hyperskill.
Пройдены все **4/4 этапа**, итоговая проверка — «Вы завершили проект!».

![Завершение проекта на Hyperskill](docs/hyperskill_completion.jpg)

## Возможности

- аннуитетные расчёты: платёж, сумма кредита или срок;
- дифференцированные платежи по месяцам;
- расчёт переплаты;
- вывод срока в годах и месяцах с правильными склонениями;
- проверка аргументов и сообщение `Incorrect parameters` при некорректном вводе.

Программа использует только стандартную библиотеку Python.

## Структура проекта

```text
credit-calculator/
├── credit_calculator.py           # итоговый калькулятор
├── stages/
│   ├── stage_1_beginning.py      # этап 1/4 «Начало»
│   ├── stage_2_dreamworld.py     # этап 2/4 «Мир снов»
│   └── stage_3_annuity_payment.py # этап 3/4 «Аннуитетный платёж»
├── tests/
│   └── test_credit_calculator.py # тесты итогового калькулятора
├── docs/
│   └── hyperskill_completion.jpg # подтверждение завершения курса
└── README.md
```

## Запуск

Требуется Python 3.

```bash
python3 credit_calculator.py --type=annuity --principal=1000000 --periods=60 --interest=10
```

```text
Your annuity payment = 21248!
Overpayment = 274880
```

Дифференцированный платёж:

```bash
python3 credit_calculator.py --type=diff --principal=500000 --periods=8 --interest=7.8
```

```text
Month 1: payment is 65750
...
Month 8: payment is 62907

Overpayment = 14628
```

### Аргументы

| Аргумент | Назначение |
|---|---|
| `--type` | тип платежа: `annuity` или `diff`; обязателен |
| `--principal` | основная сумма кредита |
| `--payment` | ежемесячный платёж; с `--type=diff` не используется |
| `--periods` | срок в месяцах |
| `--interest` | годовая процентная ставка без знака `%`; может быть дробной |

Для `annuity` укажите `--interest` и ровно два из `--principal`, `--payment`, `--periods` — оставшийся параметр будет рассчитан. Для `diff` обязательны `--principal`, `--periods` и `--interest`.

## Тесты

```bash
python3 -m unittest discover -s tests -v
```

Тесты проверяют расчёт аннуитета и дифференцированных платежей, переплату, форматирование срока в годы и месяцы и обработку некорректных параметров.

## Лицензия

[MIT](LICENSE) © 2026 Vladislav Subarev.
