# JSON Product Title Updater

This script processes JSON files containing product data and updates product titles by prepending the manufacturer name extracted from the product details.

## Features

- Processes all JSON files in the `input` folder
- Extracts manufacturer name from the "details" HTML field using the pattern "Производитель: [Manufacturer]"
- Prepends manufacturer name to product "title" field if not already present
- Prevents duplicate manufacturer names in titles (runs multiple times safely)
- Saves updated files to the `output` folder with the same filenames

## Usage

1. Place your JSON files in the `input` folder
2. Run the script:
   ```
   python process_json_files.py
   ```
3. Find the updated files in the `output` folder

## How It Works

The script processes each product in the JSON files:

1. Extracts the manufacturer from the "details" field using regex pattern `Производитель:\s*([^|<]+)`
2. Checks if the manufacturer name is already present in the title (case-insensitive)
3. If not present, prepends the manufacturer name to the title
4. Saves the updated data to the output folder

## Example

Before:
```json
{
  "title": "LBB 4114/00",
  "details": "Производитель: Bosch | Наименование: <h3>LBB 4114/00</h3>"
}
```

After:
```json
{
  "title": "Bosch LBB 4114/00",
  "details": "Производитель: Bosch | Наименование: <h3>LBB 4114/00</h3>"
}
```

## Requirements

- Python 3.x