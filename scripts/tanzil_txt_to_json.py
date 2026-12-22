"""
Convert the source text from Tanzil to JSON for easier and faster parsing.
"""
import argparse
import json


def _iter_tanzil_ayahs(tanzil_txt_path: str):
    with open(tanzil_txt_path, "r", encoding="utf-8-sig") as tanzil_txt_fd:
        for line in tanzil_txt_fd:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            surah_num, ayah_num, text = line.split("|", 2)
            surah_num = int(surah_num)
            ayah_num = int(ayah_num)

            if surah_num > 1 and ayah_num == 1:
                text = text.removeprefix("بِسْمِ ٱللَّهِ ٱلرَّحْمَـٰنِ ٱلرَّحِيمِ ")
                # Missing shadda for a couple ayahs
                text = text.removeprefix("بِّسْمِ ٱللَّهِ ٱلرَّحْمَـٰنِ ٱلرَّحِيمِ ")

            yield surah_num, ayah_num, text


def tanzil_txt_to_json_lists(tanzil_txt_path: str):
    tanzil_list = []
    for surah_num, _ayah_num, text in _iter_tanzil_ayahs(tanzil_txt_path):
        while surah_num > len(tanzil_list):
            tanzil_list.append([])
        tanzil_list[surah_num - 1].append(text)
    return tanzil_list


def tanzil_txt_to_json_objects(tanzil_txt_path: str):
    tanzil_json = {}
    for surah_num, ayah_num, text in _iter_tanzil_ayahs(tanzil_txt_path):
        if surah_num not in tanzil_json:
            tanzil_json[surah_num] = {}
        tanzil_json[surah_num][ayah_num] = text
    return tanzil_json


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("-i", "--input", type=str, required=True, help="Path to the Tanzil text file")
    parser.add_argument("-o", "--output", default="./quran-uthmani.json", type=str, help="Path to output file")
    parser.add_argument("-f", "--format", default="o", type=str, help="Format Quran as list (l) or object (o)")
    args = parser.parse_args()

    print(f"Generating JSON from {args.input}")
    if args.format == "l":
        output_json = tanzil_txt_to_json_lists(args.input)
    else:
        output_json = tanzil_txt_to_json_objects(args.input)

    print(f"Writing JSON to {args.output}")
    with open(args.output, "w", encoding="utf-8") as tanzil_json_fd:
        json.dump(output_json, tanzil_json_fd, ensure_ascii=False)
