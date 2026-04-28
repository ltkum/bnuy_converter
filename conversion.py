import yaml
import argparse
import json
from utils.handle_starting_equipment import handle_starting_equipment
from utils.handle_item_pools import handle_item_pools
from utils.handle_randomizer_args import handle_randomizer_params
from utils.handle_drops import handle_prizes
from utils.handle_glitches import handle_glitches
from utils.handle_plando import handle_locations
from utils.handle_custom_settings import handle_custom_settings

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
    source_data = {}
    try:
        with open(args.input, 'r') as json_file:
            source_data = json.load(json_file)
    except Exception as e:
        print(e)

    yaml_data = {}
    yaml_data['customizer'] = True
    yaml_data['randomizer'] = 'alttpr'

    settings = {}
    settings["custom"] = {}

    handle_randomizer_params(source_data, settings)
    handle_prizes(source_data, settings)
    handle_starting_equipment(source_data, settings)
    handle_item_pools(source_data, settings)
    handle_glitches(source_data, settings)
    handle_locations(source_data, settings)
    handle_custom_settings(source_data, settings)

    settings['name'] = source_data["vt.custom.name"] if source_data.get(
        "vt.custom.name", None) else args.input.replace('.json', '')
    settings['notes'] = source_data["vt.custom.notes"] if source_data.get(
        "vt.custom.notes", None) else "Default Description"
    settings['custom']["allow_quickswap"] = True
    settings["lang"] = "en"
    settings["tournament"] = False

    yaml_data["settings"] = settings
    with open(args.output, 'w') as yaml_file:
        yaml.dump(yaml_data, yaml_file)
