# Simple script to convert preset JSON to YAML

## Goal of the project

The goal of this project is to provide a simple script which converts a JSON ALTTPR preset made through manual customization with https://alttpr.com/en/customizer, to its YAML equivalent for storage in a preset list.

## Requirements

Python, I guess

You will also need pyYaml. If you're planning on using pipenv, the pipfile is already provided.

## How to use

On Linux
```bash
python3 conversion.py -i path/to/file.json -o another/path/to/file.yaml
```

On Windows (I suppose, I have not tried it on windows :3)

```shell
python3.exe conversion.py -i path/to/file.json -o another/path/to/file.yaml
```

Arguments : 

-i `filename` is the path to the file you want to convert. It doesn't have to end in .json, but we are expecting a JSON file

-o `filename` is the path tothe output file.
