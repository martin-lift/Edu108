# Среда за компилиране на лаптопа — 29 декември 2026 г.

Това е измереното състояние на лаптопа, на който се разработват и компилират Teacher108 и Student108. Записът е основа за сравнение с учителския компютър в кабинет 307 при следващото посещение. **Средата в кабинет 307 още не е измерена в тази проверка. Решение за уеднаквяване ще се вземе след сравнението.**

Снимката на средата е направена на 29.12.2026 г., Europe/Sofia. Събирането на данните не инсталира, обновява или премахва Python и библиотеки. Данни от ученическите бази, пароли, API ключове и частни сертификати не са включени.

## 1. Компютър и операционна система

| Параметър | Измерена стойност на лаптопа |
| --- | --- |
| Windows | Microsoft Windows 10 Pro, 64-bit |
| Версия / build | 10.0.19045 / 19045 |
| Архитектура | AMD64 / x64 |
| Процесор | Intel Core i7 M 620 @ 2.67 GHz |
| Ядра / логически процесори | 2 / 4 |
| Отчетена физическа памет | 8 375 668 736 байта, около 7.80 GiB |

Не са събирани серийни номера, MAC адреси или други идентификатори на компютъра. Поддържаните процесорни инструкции не са измерени поотделно; наблюдаваният срив по-долу не е самостоятелно доказателство коя инструкция липсва.

## 2. Кой Python действително се използва

И двете приложения се компилират с общата съществуваща виртуална среда:

```text
C:\Users\User\Documents\ChatGPT\Learn108 2\.venv\Scripts\python.exe
```

| Параметър | Стойност |
| --- | --- |
| Използван Python | CPython 3.14.0, 64-bit AMD64 |
| Пълен идентификатор | 3.14.0 (tags/v3.14.0:ebf955d, Oct 7 2025, 10:15:03) [MSC v.1944 64 bit (AMD64)] |
| Компилатор на Python | MSC v.1944 64 bit (AMD64) |
| Базова инсталация | `C:\Python314` |
| Виртуална среда | `C:\Users\User\Documents\ChatGPT\Learn108 2\.venv` |
| Системни site-packages във venv | Не — `include-system-site-packages = false` |
| pip в използваната venv | 25.2 |
| SQLite в използвания Python | 3.50.4 |
| OpenSSL на стандартния Python `ssl` | OpenSSL 3.0.18, 30 Sep 2025 |
| OpenSSL на пакета `cryptography` | OpenSSL 4.0.0, 14 Apr 2026 |

Python Launcher (`py -0p`) показва още **Python 3.12.4** в `C:\Program Files\Python312\python.exe`. Тази инсталация не се използва за разглежданите компилации. Launcher по подразбиране и командата `python` сочат към Python 3.14.

Различните версии на OpenSSL в таблицата принадлежат на различни компоненти; не трябва да се сравняват като една и съща библиотека.

## 3. Библиотеки и инструменти за компилация

| Компонент | Измерена версия | Употреба |
| --- | --- | --- |
| PySide6 / Qt | 6.12.0 / 6.12.0 | Графичен интерфейс |
| PySide6_WebEngine | 6.12.0.140 | Вграден браузър |
| PySide6_Pdf | 6.12.0.140 | Инсталиран Qt PDF компонент |
| shiboken6 | 6.12.0 | Python/Qt връзка |
| fastapi | 0.162.0 | HTTP API на Teacher108 |
| starlette | 1.10.0 | Зависимост на HTTP API |
| uvicorn | 0.54.0 | Сървър на Teacher108 |
| cryptography | 47.0.0 | Криптографски операции и сертификати |
| tzdata | 2026.6 | Часови зони |
| PyInstaller | 6.22.3 | Създаване на Windows изпълними пакети |
| pyinstaller-hooks-contrib | 2026.9 | Правила за включване на зависимости |
| Inno Setup | 6.7.3 | Създаване на Windows инсталатори |

Версията на Inno Setup е отчетена от изхода на компилатора (`Compiler engine version: Inno Setup 6.7.3`), защото файловите ProductVersion/FileVersion на този ISCC.exe връщат 0.0.0.0.

Пълен списък на 40-те инсталирани Python distributions в използваната venv:

| Пакет | Версия |
| --- | --- |
| altgraph | 0.17.5 |
| annotated-doc | 0.0.5 |
| annotated-types | 0.8.0 |
| anyio | 4.15.1 |
| attrs | 26.1.0 |
| certifi | 2026.10.23 |
| cffi | 2.1.1 |
| click | 8.5.0 |
| cryptography | 47.0.0 |
| fastapi | 0.162.0 |
| h11 | 0.16.0 |
| httpcore | 1.0.9 |
| httpx | 0.28.1 |
| idna | 3.20 |
| jsonschema | 4.26.0 |
| jsonschema-specifications | 2025.9.1 |
| opentelemetry-api | 1.45.2 |
| packaging | 26.3 |
| pefile | 2024.8.26 |
| pip | 25.2 |
| pycparser | 3.12 |
| pydantic | 2.14.2 |
| pydantic_core | 2.50.2 |
| pyinstaller | 6.22.3 |
| pyinstaller-hooks-contrib | 2026.9 |
| PySide6 | 6.12.0 |
| PySide6_Addons | 6.12.0 |
| PySide6_Essentials | 6.12.0 |
| PySide6_Pdf | 6.12.0.140 |
| PySide6_WebEngine | 6.12.0.140 |
| pywin32-ctypes | 0.2.3 |
| referencing | 0.37.0 |
| rpds-py | 2026.9.1 |
| setuptools | 84.2.1 |
| shiboken6 | 6.12.0 |
| starlette | 1.10.0 |
| typing-inspection | 0.4.4 |
| typing_extensions | 4.16.0 |
| tzdata | 2026.6 |
| uvicorn | 0.54.0 |

Това е инвентар на инсталираното във venv. Той не означава, че всяко приложение зарежда всеки пакет при всяко стартиране. PyInstaller включва установените зависимости според кода и `.spec` файла.

## 4. Изходен код и точни команди

Работна папка:

```text
C:\Users\User\Documents\ChatGPT\Learn108 2
```

| Проект | Версия | Изходен код |
| --- | --- | --- |
| Teacher108 преди поправката | 0.38.25 | [b341bd9](https://github.com/martin-lift/Teacher108/commit/b341bd90d0825b37ede8d0905fd2f5fe026ad56a) |
| Teacher108 с поправката | 0.38.26 | [b4b18a1](https://github.com/martin-lift/Teacher108/commit/b4b18a1) |
| Student108 | 2.4.8 | [221ae62](https://github.com/martin-lift/Student108/commit/221ae62a0a3f348b59fcac39323154cfff73a8a9) |

Командите се изпълняват от папката на съответния проект. Използва се изрично Python от общата venv, а не произволният `python` в PATH.

Teacher108:

```powershell
..\.venv\Scripts\python.exe -m PyInstaller --noconfirm Teacher108.spec
& 'C:\Users\User\AppData\Local\Programs\Inno Setup 6\ISCC.exe' installer\setup.iss
```

Student108:

```powershell
..\.venv\Scripts\python.exe -m PyInstaller --noconfirm Student108.spec
& 'C:\Users\User\AppData\Local\Programs\Inno Setup 6\ISCC.exe' installer\setup.iss
```

Използват се съществуващите `.spec` файлове: Windows x64, отделна папка с EXE и `_internal`, `console=False`, `upx=False`, `optimize=0`. По време на тези локални компилации не се изпълнява автоматично `pip install` и не се сменят версии на библиотеки.

Резултатите са в `Teacher108\dist\Teacher108`, `Student108\dist\Student108` и `dist\Installers` във всеки проект. Създадените инсталатори включват Python runtime и нужните библиотеки от средата за компилация. Инсталираните приложения не използват директно разработващата `.venv`.

Настоящи конфигурирани места на лаптопа:

| Приложение | Инсталация | Споделени данни |
| --- | --- | --- |
| Teacher108 | `C:\Program Files\Teacher108` | `C:\ProgramData\Teacher108` |
| Student108 | `C:\Program Files\Student108` | `C:\ProgramData\Student108` |

Пътищата се определят от `HKLM\SOFTWARE\108\Apps\<приложение>` (`InstallRoot`, `DataRoot`) чрез модула `paths`. При сравнението в кабинет 307 трябва да се прочетат неговите реални настройки. Не трябва да се заменят с лаптопските пътища.

## 5. Какво в момента не гарантира еднаква среда

В `requirements.txt` се задават диапазони, а не точни версии:

```text
# Teacher108
PySide6>=6.8,<7
fastapi>=0.115,<1
uvicorn>=0.34,<1
cryptography>=44,<48
tzdata>=2025.1

# Student108
PySide6>=6.8,<7
cryptography>=44,<48
```

В тези два проекта няма lock файл с точни версии на всички преки и транзитивни зависимости. PyInstaller също се инсталира без точна версия в описания GitHub workflow. Git синхронизира изходния код и файловете с изисквания, но не синхронизира автоматично локално инсталираните библиотеки.

В GitHub Actions към записаните commits Teacher108 използва `python-version: '3.14'`, а Student108 — `'3.13'`. Това описва GitHub машините за компилация, а не измерена среда на компютъра в кабинет 307. Локално на този лаптоп и двата проекта се компилират с Python 3.14.0.

Днес не се въвеждат нов lock файл, нова обща Python версия или промени в средата на другия компютър.

## 6. Наблюдаваният проблем с BLAKE2s

При стартиране на Teacher108 0.38.25 диагностиката на SQL заявки извиква `hashlib.blake2s(..., digest_size=12)`. На този лаптоп процесът се прекратява с Windows exception `0xc000001d` / `Illegal instruction`.

Проблемът е възпроизведен и в отделен Python процес само с операция върху константен текст, без Teacher108 и без отваряне на база. Python стекът при стартирането сочи `teacher108/timed_sqlite.py`, `statement_key`.

В тази Python сборка `hashlib.blake2s` принадлежи на вградения модул `_blake2` (`origin: built-in`), а `hashlib.sha256` — на `_hashlib`. Това е част от Python runtime; фиксирането само на pip пакетите не е достатъчно, за да се установи причината за различното поведение на друг компютър. Не е доказано коя конкретна процесорна инструкция или коя разлика между сборките стои в основата.

Одобрената поправка в Teacher108 0.38.26 заменя само отпечатъка на SQL заявките в диагностиката със SHA256. Логиката за измерване и групиране се запазва. Не се променят базите, форматът на мисиите, удостоверяването или настройките на средата.

Петте съществуващи теста в `test_performance_log.py` минават след поправката: бавни четения, повторени заявки, групиране между връзки, транзакции/изчакване, HTTP/SQL контекст и обработката на диагностичния лог. Това са проверки на поправката; не са твърдение за еднаквост с още непроверения компютър в кабинет 307.

За идентифициране на точната Python сборка при бъдещото сравнение са записани SHA256 контролните суми на основните runtime файлове:

| Файл на лаптопа | SHA256 |
| --- | --- |
| `C:\Python314\python.exe` | `467014615a5255aca450ae88100dd2caf887da87657f00e3c2171ec44a685aec` |
| `C:\Python314\python314.dll` | `f1722bd369d79fecbc85f3ed2790c30c330b9413fd74332f95b086e60dfacc2a` |
| `C:\Python314\DLLs\_hashlib.pyd` | `052f824d5e3a046aa401efef86307c0c7746a0d8ff85c855d4225d6fe565bb07` |
| `C:\Python314\DLLs\_ssl.pyd` | `1edd9575243ae8322f6a21e9eecc933701c5820f05e7b0ebc0b51cb80592da77` |

Контролните суми са диагностични идентификатори на файловете. Самото им съвпадение не доказва еднакъв процесор или еднакво поведение на двата компютъра.

## 7. Какво да измерим в кабинет 307

При следващото посещение да се събере същият набор, преди да се сменят Python или библиотеки:

1. Windows версия/build, x64 архитектура, модел на процесора, ядра и RAM.
2. `py -0p`, пълен `sys.version`, `sys.executable`, `sys.prefix`, `sys.base_prefix`, `platform.python_build()` и `platform.python_compiler()` от **реално използваната** venv.
3. Пълен списък на distributions с имена и точни версии от тази venv; отделно версиите на Qt, SQLite, Python `ssl` и OpenSSL на `cryptography`.
4. Версии на PyInstaller, hooks и Inno Setup, действителни команди, `.spec` файлове и build/output папки.
5. Commit и версия на всяко приложение; какъв пакет е действително инсталиран; настроени `InstallRoot` и `DataRoot`.
6. Идентификатори/контролни суми на Python runtime файловете и поведението на SQL диагностиката. Да не се приема, че средата е същата само защото приложението стартира.

Команди за начално събиране от използваната venv, без инсталация на пакети:

```powershell
py -0p
<venv>\Scripts\python.exe -c "import sys,platform; print(sys.version); print(sys.executable); print(sys.prefix); print(sys.base_prefix); print(platform.python_build()); print(platform.python_compiler())"
<venv>\Scripts\python.exe -m pip list --format=json
<venv>\Scripts\python.exe -c "import sqlite3,ssl; from PySide6.QtCore import qVersion; print(sqlite3.sqlite_version); print(ssl.OPENSSL_VERSION); print(qVersion())"
```

Едва след съпоставка на двата отчета ще се изберат обща версия на Python, точни версии на зависимости и начин за възпроизводима компилация. Този документ е измерване за сравнение, а не инструкция лаптопската среда веднага да се наложи в кабинета.
