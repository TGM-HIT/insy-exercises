"""Vorgegebenes Werkzeug: wendet ein XSLT-Stylesheet (Version 1.0) auf eine XML-Datei an."""

import argparse
from pathlib import Path
import sys

from lxml import etree


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("xml", help="Eingabedatei, z. B. quellen/nbp-antwort.xml")
    parser.add_argument("xsl", help="XSLT-Stylesheet, z. B. nbp-zu-wechselkurse.xsl")
    parser.add_argument("ausgabe", help="Zieldatei, z. B. ausgabe/wechselkurse.xml")
    args = parser.parse_args(argv)
    try:
        transformation = etree.XSLT(etree.parse(args.xsl))
        ergebnis = transformation(etree.parse(args.xml))
        for meldung in transformation.error_log:
            print(f"XSLT-HINWEIS: {meldung.message}", file=sys.stderr)
        Path(args.ausgabe).parent.mkdir(parents=True, exist_ok=True)
        Path(args.ausgabe).write_bytes(bytes(ergebnis))
    except (etree.XMLSyntaxError, etree.XSLTError, etree.XSLTParseError, LookupError, OSError) as fehler:
        print(f"TRANSFORMATION FEHLGESCHLAGEN: {fehler}", file=sys.stderr)
        return 1
    print(f"GESCHRIEBEN: {args.ausgabe} (Stylesheet: {args.xsl})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
