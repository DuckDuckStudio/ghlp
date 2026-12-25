# /// script
# requires-python = ">=3.12"
# dependencies = [
#   "pyyaml==6.0.5",
#   "ajaw>=1.1.2",
# ]
# ///

"""
python scripts/get_lang_color.py <location>

从 linguist 获取语言对应的颜色数据。
"""

import argparse
import json
from pathlib import Path

import ajaw
import yaml


def main() -> None:
    """
    主函数。
    """

    ajaw.load_translations()

    parser = argparse.ArgumentParser(description="从 linguist 获取语言对应的颜色数据。")
    parser.add_argument(
        "location",
        type=Path,
        help="linguist 仓库根目录或 languages.yml 文件的路径。",
    )
    args = parser.parse_args()

    yaml_file_path = _get_yaml_file_path(args.location)
    color_data = _read_color_data(yaml_file_path)
    json_file_path = Path(__file__).parent.parent / "src/languages.json"

    with open(json_file_path, "w", encoding="utf-8") as json_f:
        json_f.write(json.dumps(color_data, indent=4, ensure_ascii=False))

    print(f"✓ 数据已写入 {json_file_path.relative_to(Path.cwd(), walk_up=True)}")


def _read_color_data(yaml_file_path: Path) -> dict[str, str]:
    """
    从 `languages.yml` 文件中读取语言颜色数据。

    Args:
        yaml_file_path: `languages.yml` 文件的路径。

    Returns:
        dict[str, str]: 包含语言名称和对应颜色的字典。
    """

    with open(yaml_file_path, encoding="utf-8") as f:
        yaml_data = yaml.safe_load(f)

    color_data: dict[str, str] = {}
    for lang, data in yaml_data.items():
        try:
            color_data[lang] = data["color"]
        except KeyError:
            print(f"跳过 {lang}，因为没有 color 数据。")

    return color_data


def _get_yaml_file_path(location: Path) -> Path:
    """
    从给定的路径中获取 `languages.yml` 文件的路径。

    Args:
        location: linguist 仓库根目录或 `languages.yml` 文件的路径。

    Returns:
        Path: `languages.yml` 文件的路径。

    Raises:
        FileNotFoundError: 在给定路径中找不到 `languages.yml` 文件。
    """

    if location.is_file() and location.name == "languages.yml":
        return location

    if location.is_dir():
        yaml_file_path = location / "lib" / "linguist" / "languages.yml"
        if yaml_file_path.is_file():
            return yaml_file_path

    raise FileNotFoundError(f"在 {location} 中找不到 languages.yml 文件。")


if __name__ == "__main__":
    main()
