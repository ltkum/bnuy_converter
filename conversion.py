from sympy import true
import yaml
import argparse
import json
from utils.handle_starting_equipment import convert_starting_equipment
from utils.handle_item_pools import convert_item_pool

parser = argparse.ArgumentParser(
    prog="Bnuy Convert",
    description=
    "A simple script to convert a JSON ALTTPR preset into a YAML preset")

parser.add_argument('-i',
                    '--input',
                    help='path to the JSON file you would like to convert')
parser.add_argument('-o',
                    '--output',
                    help='path where to write your YAML file once converted')

if __name__ == "__main__":

    args = parser.parse_args()
    if not args.input or not args.output:
        parser.print_help()
        if not args.input:
            print(
                'Missing Argument : input file. Use the -i option to specify which file you would like to convert'
            )
        if not args.output:
            print(
                'Missing Argument : output file. Use the -o option to specify the path where your file should be written to'
            )
    json_data = {}
    try:
        with open(args.input, 'r') as json_file:
            json_data = json.load(json_file)
    except Exception as e:
        print(e)

    yaml_data = {}
    # Step 1 : name, description, etc
    yaml_data['goal_name'] = json_data["vt.custom.name"] if json_data.get(
        "vt.custom.name", None) else args.input.replace('.json', '')
    yaml_data['customizer'] = True
    yaml_data['description'] = json_data["vt.custom.notes"] if json_data.get(
        "vt.custom.notes", None) else "Default Description"
    # Step 2 : settings
    yaml_data['settings'] = {}
    yaml_data['settings']['eq'] = convert_starting_equipment(
        json_data.get('vt.custom.equipment', None))

    yaml_data['settings']['custom'] = {}
    yaml_data['settings']['custom']['item'] = convert_item_pool(
        json_data.get('vt.custom.items', None))
    with open(args.output, 'w') as yaml_file:
        yaml.dump(yaml_data, yaml_file)
