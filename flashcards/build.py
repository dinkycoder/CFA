"""Build the flashcard pages from template.html + cards.json.
usage: python3 build.py [artifact_out]"""
import json, sys, pathlib
here = pathlib.Path(__file__).parent
cards = json.loads((here / "cards.json").read_text())
data = json.dumps([{"t": c["t"], "d": c["d"], "l": c["l"]} for c in cards], ensure_ascii=False)
body = (here / "template.html").read_text().replace("__DATA__", data)
head, rest = body.split("</style>", 1)
(here / "index.html").write_text(
    '<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
    '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n'
    + head + "</style>\n</head>\n<body>" + rest + "</body>\n</html>\n")
if len(sys.argv) > 1:
    pathlib.Path(sys.argv[1]).write_text(body)
