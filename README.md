# Konwerter JSON / XML / YAML

Projekt wykonany w ramach Laboratorium 5-6 z przedmiotu Narzędzia w branży IT.

Program służy do konwersji danych między formatami JSON, YAML oraz XML.

## Uruchomienie

```bash
python project.py plik_wejsciowy.json plik_wyjsciowy.yml
```

Przykłady:

```bash
python project.py examples/sample.json examples/output.yml
python project.py examples/sample.yml examples/output.xml
python project.py examples/sample.xml examples/output.json
```

## Instalacja

W PowerShell:

```powershell
.\installResources.ps1
```

## Budowanie pliku EXE

```powershell
pyinstaller.exe --onefile project.py
```

Plik wykonywalny zostanie zapisany w folderze `dist`.
