from flask import Flask, request, jsonify
import csv

app = Flask(__name__)


def load_allergens():
    data = {}
    with open('allergens.csv', newline='') as f:
        reader = csv.DictReader(f)
        for row in reader:
            item_key = row['item'].strip().lower()
            entry = {
                'ingredient': row['ingredient'].strip(),
                'allergen': row['allergen'].strip()
            }
            data.setdefault(item_key, []).append(entry)
    return data


allergen_data = load_allergens()


@app.route('/allergens', methods=['GET'])
def get_allergens():
    item_name = request.args.get('menu_item_name', '').strip().lower()
    if item_name in allergen_data:
        return jsonify({
            "item": item_name,
            "allergens": allergen_data[item_name]
        })
    else:
        return jsonify({"error": "Item not found"}), 404


if __name__ == '__main__':
    app.run(port=5002)
