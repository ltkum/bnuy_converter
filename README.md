# Simple script to convert preset JSON to YAML

## Goal of the project

The goal of this project is to provide a simple script which converts a JSON preset made through manual customization with https://alttpr.com/en/customizer, to its YAML equivalent for storage in a preset lists.

## Requirements

Python, I guess

## How to use

On Linux
```bash
python3 conversion.py -i path/to/file.json -o another/path/to/file.yaml
```

On Windows

```
python3.exe conversion.py -i path/to/file.json -o another/path/to/file.yaml
```

Arguments : 

-i `filename` is the path to the file you want to convert. It doesn't have to end in .json, but we are expecting a JSON file

-o `filename` is the path tothe output file.
