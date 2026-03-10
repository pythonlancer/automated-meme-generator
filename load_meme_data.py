from typing import TypedDict # we need this to give our meme dat strict structure
import json

# Defines the data structure for a meme template, including metadata, styling, and text placement details.
class MemeData(TypedDict):
    id: int
    name: str
    alternative_names: list[str]
    file_path: str
    font_path: str
    text_color: str
    text_stroke: bool
    usage_instructions: str
    number_of_text_fields: int
    text_coordinates_xy_wh: list[list[int]]
    example_output: list[str]

# Loads meme template data from the [meme_data.json] JSON file and converts each entry into a MemeData object which is class 'dict'
def load_meme_data() -> list[MemeData]:
    with open("meme_data.json", "r") as file:
        meme_data: list[dict] = json.load(file)
    return [MemeData(**meme) for meme in meme_data]

# Reads the raw meme template [meme_data.json] JSON file and returns its contents as a string.
def load_meme_data_only_string() -> str:
    with open("meme_data.json", "r") as file:
        meme_data: str = file.read()
    return meme_data

# Ensures the following code only runs when the script is executed directly (not when imported as a module)
if __name__ == "__main__":

    meme_data_loaded = load_meme_data() # Loads meme data from JSON and converts it into structured MemeData objects
    string_data = load_meme_data_only_string() # Loads the raw JSON meme data as a plain string
