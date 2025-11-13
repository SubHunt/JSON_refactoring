import os
import json
import re
from pathlib import Path


def extract_manufacturer(details_html):
    """
    Extract manufacturer from HTML details string.
    Looks for pattern: "Производитель: [Manufacturer]"
    """
    # Look for the manufacturer pattern in the details HTML
    match = re.search(r'Производитель:\s*([^|<]+)', details_html)
    if match:
        manufacturer = match.group(1).strip()
        # Remove any HTML tags if present
        manufacturer = re.sub(r'<[^>]+>', '', manufacturer).strip()
        return manufacturer
    return None


def update_product_title(product):
    """
    Update product title by prepending manufacturer if not already present.
    """
    title = product.get('title', '')
    details = product.get('details', '')

    if not title or not details:
        return product

    manufacturer = extract_manufacturer(details)

    if not manufacturer:
        return product

    # Check if manufacturer is already in the title (case insensitive)
    if manufacturer.lower() in title.lower():
        return product

    # Prepend manufacturer to title
    product['title'] = f"{manufacturer} {title}"
    return product


def process_json_file(input_path, output_path):
    """
    Process a single JSON file, update product titles, and save to output.
    """
    try:
        with open(input_path, 'r', encoding='utf-8') as f:
            data = json.load(f)

        # Process each product in the JSON array
        updated_data = []
        for product in data:
            updated_product = update_product_title(product)
            updated_data.append(updated_product)

        # Save updated data to output file
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(updated_data, f, ensure_ascii=False, indent=2)

        print(f"Processed: {input_path} -> {output_path}")
        return True
    except Exception as e:
        print(f"Error processing {input_path}: {str(e)}")
        return False


def main():
    input_folder = 'input'
    output_folder = 'output'

    # Create output folder if it doesn't exist
    Path(output_folder).mkdir(exist_ok=True)

    # Process all JSON files in input folder
    processed_count = 0
    error_count = 0

    for filename in os.listdir(input_folder):
        if filename.endswith('.json'):
            input_path = os.path.join(input_folder, filename)
            output_path = os.path.join(output_folder, filename)

            if process_json_file(input_path, output_path):
                processed_count += 1
            else:
                error_count += 1

    print(f"\nProcessing complete!")
    print(f"Files processed: {processed_count}")
    print(f"Files with errors: {error_count}")


if __name__ == "__main__":
    main()
