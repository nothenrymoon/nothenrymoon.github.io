import json
from pathlib import Path
from datetime import datetime

posts_path = Path(__file__).resolve().parent

# main stuff
drawings_path = posts_path / "drawings"
books_path = posts_path / "books"
comics_path = posts_path / "comics"

drawings_output = posts_path / "drawings.json"
books_output = posts_path / "books.json"
comics_output = posts_path / "comics.json"

# random stuff
videoclips_path = posts_path / "videoclips"

videoclips_output = posts_path / "videoclips.json"

# extensions
image_extensions = {
    ".png",
    ".jpg",
    ".jpeg",
    ".gif",
    ".webp",
    ".avif"
}
video_extensions = {
    ".webm",
    ".mp4"
}

# ================================================================================ #
# DRAWINGS
# ================================================================================ #

def parse_date(filename):
    date = filename.split("@", 1)[1]
    date = date.rsplit(".", 1)[0]

    return datetime.strptime(
        date,
        "%d-%b-%Y"
    )


drawings_manifest = {}

for category in drawings_path.iterdir():

    if not category.is_dir():
        continue

    files = [
        file
        for file in category.iterdir()
        if file.is_file()
        and file.suffix.lower() in image_extensions
    ]

    thumbnail_path = category / "thumbnail"

    thumbnails = []

    if thumbnail_path.is_dir():
        thumbnails = [
            file
            for file in thumbnail_path.iterdir()
            if file.is_file()
            and file.suffix.lower() in image_extensions
        ]

    category_data = []

    for file in files:

        filename = file.stem

        parts = filename.split("@", 1)

        name = parts[0]

        thumbnail = None

        for thumb in thumbnails:
            if thumb.stem == name:
                thumbnail = thumb.name
                break

        category_data.append({
            "file": file.name,
            "thumbnail": thumbnail
        })

    category_data.sort(
        key=lambda item: parse_date(item["file"]),
        reverse=True
    )

    drawings_manifest[category.name] = category_data


drawings_manifest = dict(sorted(drawings_manifest.items()))

with drawings_output.open("w", encoding="utf-8") as file:
    json.dump(
        drawings_manifest,
        file,
        indent=2,
        ensure_ascii=False
    )
    file.write("\n")


# ================================================================================ #
# BOOKS
# ================================================================================ #

books_manifest = {}

for folder in books_path.iterdir():

    if not folder.is_dir():
        continue

    cover = None

    for file in folder.iterdir():
        if (
            file.is_file()
            and file.stem.lower() == "cover"
            and file.suffix.lower() in image_extensions
        ):
            cover = file.name
            break

    books_manifest[folder.name] = {
        "cover": cover
    }


with books_output.open("w", encoding="utf-8") as file:
    json.dump(
        books_manifest,
        file,
        indent=2,
        ensure_ascii=False
    )
    file.write("\n")


# ================================================================================ #
# COMICS
# ================================================================================ #

comics_manifest = {}

for category in comics_path.iterdir():

    if not category.is_dir():
        continue

    category_data = {}

    for folder in category.iterdir():

        if not folder.is_dir():
            continue

        coverThumb = None

        for file in folder.iterdir():
            if (
                file.is_file()
                and file.stem.lower() == "coverthumb"
                and file.suffix.lower() in image_extensions
            ):
                coverThumb = file.name

        category_data[folder.name] = {
            "coverThumb": coverThumb
        }

    comics_manifest[category.name] = dict(sorted(category_data.items()))


comics_manifest = dict(sorted(comics_manifest.items()))

with comics_output.open("w", encoding="utf-8") as file:
    json.dump(
        comics_manifest,
        file,
        indent=2,
        ensure_ascii=False
    )
    file.write("\n")
    
# ================================================================================ #
# VIDEO CLIPS
# ================================================================================ #

videoclips_manifest = {}

for folder in videoclips_path.iterdir():

    if not folder.is_dir():
        continue

    files = [
        file
        for file in folder.iterdir()
        if file.is_file()
        and file.suffix.lower() in video_extensions |  {".txt"}
    ]

    thumbnail_path = folder / "thumbnail"

    thumbnails = []

    if thumbnail_path.is_dir():
        thumbnails = [
            file
            for file in thumbnail_path.iterdir()
            if file.is_file()
            and file.suffix.lower() in image_extensions
        ]

    category_data = []

    for file in files:

        filename = file.stem

        parts = filename.split("@", 1)

        name = parts[0]

        thumbnail = None
        external = False

        if file.suffix.lower() == ".txt":
            video_url = file.read_text(encoding="utf-8").strip()
            external = True
        else:
            video_url = None

        for thumb in thumbnails:
            if thumb.stem == name:
                thumbnail = thumb.name
                break

        category_entry = {
            "file": file.name,
            "thumbnail": thumbnail
        }

        if external:
            category_entry["url"] = video_url
            category_entry["external"] = True

        category_data.append(category_entry)

    category_data.sort(
        key=lambda item: item["file"].lower()
    )

    videoclips_manifest[folder.name] = category_data

videoclips_manifest = dict(sorted(videoclips_manifest.items()))

with videoclips_output.open("w", encoding="utf-8") as file:
    json.dump(
        videoclips_manifest,
        file,
        indent=2,
        ensure_ascii=False
    )
    file.write("\n")
    
# ================================================================================ #
# END
# ================================================================================ #

print("End")
print(drawings_output)
print(books_output)
print(comics_output)
print(videoclips_output)