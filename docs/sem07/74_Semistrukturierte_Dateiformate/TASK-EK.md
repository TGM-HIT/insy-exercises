---
hide:
  - navigation
---

# "*Wechselkurse mit XPath, XSLT und DOM verarbeiten*" - Taskdescription

## Einführung

Die GK-Aufgabe [Lieferantenangebote mit XML vergleichen](TASK.md) übertrug die Kurse der
Nationalbank von Hand in ein eigenes XML-Dokument. Diese erweiterte Übung ersetzt diesen
Schritt durch eine automatisierte Verarbeitung. Dieselbe Kurstabelle wird mit **XPath**
abgefragt, mit **XSLT** in das vereinbarte Austauschformat transformiert und mit dem **DOM**
zu einem Vergleichsdokument verarbeitet. Die Ergebnisse werden mit der DTD aus der
GK-Aufgabe geprüft.

Ein größerer Datenbestand wird damit nicht von Hand, sondern mit wiederverwendbaren
Regeln verarbeitet. Die Regeln müssen bei jeder Änderung der Quelle erneut gelten.

**Dein Auftrag:** Verarbeite die gespeicherte NBP-Antwort mit XPath, XSLT und DOM und
erzeuge daraus ein Austauschdokument, eine HTML-Übersicht und ein Vergleichsdokument.
Die Empfehlung muss mit dem Ergebnis der GK-Aufgabe übereinstimmen.

## Ziele

* XPath-Ausdrücke formulieren, mit denen gezielt Werte und Knoten aus einem XML-Dokument abgefragt werden.
* Ein XSLT-Stylesheet schreiben, das XML in ein anderes Austauschformat transformiert.
* Mit dem DOM ein XML-Dokument einlesen, Werte berechnen und ein neues Dokument aufbauen.
* Das Ergebnis einer Transformation mit einer DTD prüfen und die Fehlerquelle eingrenzen.

## Kompetenzzuordnung

#### EK INSY – Integration von Informationssystemen

Bezug zum [Lehrplan, 7. Semester](https://github.com/TGM-HIT/insy-exercises/blob/main/docs/Lehrplan.md): „Daten aus Informationssystemen
darstellen und interpretieren“. Die erweiterte Kompetenz umfasst das gezielte Abfragen,
das regelbasierte Transformieren und das programmatische Aufbauen semistrukturierter
Daten.

Die Übung umfasst die Teile A bis C als Grundanforderungen. Die erweiterten
Anforderungen vertiefen die Prüfung und den Umgang mit Fehlern.

## Voraussetzungen

* Abgeschlossene GK-Aufgabe *Lieferantenangebote mit XML vergleichen*, insbesondere die DTD und das Austauschformat.
* Grundkenntnisse zu XML-Elementen, Attributen, Namensräumen und Wohlgeformtheit.
* Grundkenntnisse in Python: Dateien lesen, Funktionen, Schleifen und Dictionaries.
* Terminal, Texteditor und **bereits installiertes Python 3.14**; Internet für eine optionale Live-Abfrage.

Die Ausgangsdateien liegen im Ordner [project-ek](project-ek/). Sie enthalten die
gespeicherte NBP-Antwort, die DTD, die Angebotsdatei und zwei vorgegebene Werkzeuge.
Du erstellst alle Stylesheets und Skripte selbst.

<details class="info">
<summary>Einrichtung und Befehle – etwa zehn Minuten</summary>

<p>Öffne ein Terminal im Ordner <code>project-ek</code>. Unter Windows / PowerShell:</p>
<pre><code class="language-powershell">py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
</code></pre>
<p>In den folgenden Befehlen steht <code>python</code> für <code>.\.venv\Scripts\python.exe</code>.
Linux/macOS: <code>python3.14 -m venv .venv</code>, danach <code>.venv/bin/python</code> verwenden.
Die Projektdateien werden mit <code>-X utf8</code> ausgeführt, damit Umlaute korrekt
angezeigt werden.</p>

</details>

## Detaillierte Aufgabenbeschreibung

### Grundanforderungen

**Ein Datenfluss, mehrere Werkzeuge:**
`quellen/nbp-antwort.xml` → XPath (Abfragen) → XSLT (Austauschformat) → DTD-Prüfung →
DOM (Vergleich) → `ausgabe/vergleich.xml`. Die Originalantwort bleibt unverändert.
Alle Ergebnisse entstehen im Ordner `ausgabe/`.

| Unterrichtseinheit | Arbeit am Auftrag |
| --- | --- |
| 1 | Einrichtung, XPath-Abfragen (Teil A) – 50 Minuten |
| 2 | XSLT-Transformation und HTML-Übersicht (Teil B) – 50 Minuten |
| 3 | DOM-Vergleich (Teil C) – 50 Minuten |
| 4 | Prüfung, erweiterte Anforderungen, Fragestellungen, Dokumentation und Abgabe – 50 Minuten |

#### 1. XPath-Abfragen auf der NBP-Antwort

Lege die Datei `xpath_abfragen.py` an. Sie enthält ein Dictionary mit sieben
XPath-Ausdrücken. Jeder Ausdruck liefert genau einen der folgenden Werte:

* die Anzahl der Kurstabellen (`ArrayOfExchangeRatesTable`),
* das Kursdatum (`EffectiveDate`),
* den Kurs für EUR und für CZK (jeweils `Mid`),
* den Namen der Währung CZK (`Currency`),
* die Anzahl der Währungen mit einem Kurs über 1 PLN,
* die Codes dieser Währungen als Liste.

Das Skript lädt die Datei mit `lxml` und gibt jedes Ergebnis mit seiner Beschreibung aus.
Die Ausgabe muss unter anderem `EUR-Kurs (PLN je EUR): 4.4559`, `CZK-Kurs (PLN je CZK): 0.1822`
und `Anzahl Währungen über 1 PLN: 10` zeigen.

<details class="example">
<summary>Ausführen</summary>

<pre><code class="language-bash">python -X utf8 xpath_abfragen.py
</code></pre>

</details>

#### 2. XSLT: Austauschformat erzeugen

Schreibe das Stylesheet `nbp-zu-wechselkurse.xsl` (XSLT 1.0). Es erzeugt aus der NBP-Antwort
ein Dokument, das den Regeln des Austauschformats aus der GK-Aufgabe entspricht:

* Wurzelelement `wechselkurse` mit den Attributen `basis="PLN"` und `datum` (Kursdatum aus `EffectiveDate`),
* ein Element `quelle` mit der Anfrage-URL als Text,
* ein Element `kurs` mit dem Attribut `waehrung` für **EUR** und **CZK**; der Kurs stammt aus `Mid`,
* ein Element `kurs` für **PLN** mit dem Wert `1`,
* am Ende ein Element `hinweis` mit der Tabellennummer (`No`).

Die Werte sollen über XPath aus der Antwort gelesen werden, nicht als feste Zahlen im Stylesheet.
Ausnahmen sind die Anfrage-URL und der Kurs für PLN.

Die Transformation erfolgt mit dem vorgegebenen Werkzeug:

<pre><code class="language-bash">python -X utf8 transformieren.py quellen/nbp-antwort.xml nbp-zu-wechselkurse.xsl ausgabe/wechselkurse.xml
</code></pre>

Prüfe das Ergebnis danach mit der DTD aus der GK-Aufgabe:

<pre><code class="language-bash">python -X utf8 pruefen.py dtd ausgabe/wechselkurse.xml schema/wechselkurse.dtd
</code></pre>

#### 3. XSLT: HTML-Kursübersicht

Schreibe das Stylesheet `kursuebersicht.xsl` mit der Ausgabemethode `html`. Es liest die
Datei `ausgabe/wechselkurse.xml` und erzeugt eine HTML-Seite mit:

* einer Überschrift `Wechselkurse (Basis PLN)`,
* dem Kursdatum,
* einer Tabelle mit den Spalten **Währung** und **PLN je Einheit**, sortiert nach Währung.

<pre><code class="language-bash">python -X utf8 transformieren.py ausgabe/wechselkurse.xml kursuebersicht.xsl ausgabe/kursuebersicht.html
</code></pre>

Öffne die Datei `ausgabe/kursuebersicht.html` im Browser und prüfe, ob alle drei Währungen
mit den richtigen Werten erscheinen.

#### 4. DOM: Angebote vergleichen

Schreibe das Skript `angebote_dom.py`. Es verwendet das Modul `xml.dom.minidom` und liest:

* die Kurse aus `ausgabe/wechselkurse.xml`,
* die Angebote aus `angebote.xml`, mit Warenpreis und Versand in der Währung des Angebots.

Für jedes Angebot werden die Gesamtkosten in Euro berechnet:

$$
\text{Gesamt} = \frac{(\text{Warenpreis} + \text{Versand}) \times \text{Kurs der Währung}}{\text{Kurs EUR}}
$$

Rechne mit `decimal.Decimal` und runde erst das Endergebnis auf Cent (kaufmännisch, `ROUND_HALF_UP`).
Das Vergleichsdokument `ausgabe/vergleich.xml` wird **über DOM-Methoden** aufgebaut,
etwa `createElement`, `setAttribute`, `createTextNode` und `appendChild`. Ein XML-Text darf
nicht als Zeichenkette zusammengesetzt werden. Das Dokument hat folgenden Aufbau:

* Wurzelelement `vergleich` mit den Attributen `basis="EUR"` und `kursdatum`,
* je Angebot ein Element `angebot` mit dem Attribut `id`, den Kindelementen `gesamt`
  (Attribut `waehrung="EUR"`) und `ersparnis` (Differenz zum bisherigen Lieferanten AT),
* ein Element `empfehlung` mit der `id` des günstigsten Angebots.

Die erwarteten Gesamtkosten lauten: AT 192,00 €, PL 190,76 €, CZ 169,69 €. Empfehlung: `cz`.

<pre><code class="language-bash">python -X utf8 angebote_dom.py
python -X utf8 pruefen.py xml ausgabe/vergleich.xml
</code></pre>

Die DTD-Prüfung entfällt für `vergleich.xml`, weil es eine andere Struktur als das
Austauschformat hat. Die Wohlgeformtheit wird aber geprüft.

### Erweiterte Anforderungen

#### 5. Fehlerkette nachweisen

Lege absichtlich einen Fehler in ein Stylesheet, indem du etwa das Element `quelle`
weglässt. Erzeuge daraus eine Testdatei unter `ausgabe/fehler/` und prüfe sie.
Dokumentiere, welche Prüfung den Fehler findet, welche Meldung erscheint und an welcher
Stelle der Fehler im Stylesheet liegt. Die Testdatei wird nicht abgegeben.

#### 6. Gleichstand im DOM-Skript behandeln

Sind zwei oder mehr Angebote gleich günstig, muss das Skript alle günstigsten Angebote
als `empfehlung` ausgeben. Prüfe dies mit einer eigenen Testdatei, in der zwei Angebote
denselben Betrag haben. Dokumentiere das Ergebnis.

## Fragestellungen

Beantworte die folgenden Fragen in der Dokumentation unter *Theorie*. Jede Antwort umfasst
ein bis drei kurze Sätze. Die Bearbeitung ist innerhalb der vier Unterrichtseinheiten
mit etwa 15 bis 20 Minuten eingeplant.

1. **DOM und Parser:** Worin unterscheidet sich das DOM von einem ereignisbasierten Parser (SAX)? Nenne je einen Einsatzfall für beide Ansätze.
2. **XPath-Ergebnisse:** Warum liefert `count(...)` eine Zahl, `string(...)` einen Text und `//Rate/Code/text()` eine Menge von Knoten? Begründe mit deinen Ausdrücken aus Teil A.
3. **XSLT-Bausteine:** Was bewirken `xsl:template match`, `xsl:for-each`, `xsl:attribute` und die Attributwertschablone `{Code}` in deinem Stylesheet?
4. **Transformation und Gültigkeit:** Eine XSLT-Transformation erzeugt XML, das nicht automatisch DTD-gültig ist. Erkläre anhand deines Fehlerversuchs (Erweiterte Anforderung 5), wer die Gültigkeit prüfen muss und warum.
5. **Zahlen im Programm:** Begründe, warum das DOM-Skript `Decimal` statt `float` verwendet. Welche Rolle spielt die Rundung erst am Ende?
6. **Werkzeugwahl:** Welche Aufgabe in dieser Übung hättest du lieber mit XSLT, welche lieber mit DOM und Python gelöst? Begründe deine Wahl.

## Abgabe

Gib **eine gemeinsame Abgabe** mit folgenden Dateien ab:

* `DOKUMENTATION.md` mit den Abschnitten gemäß der Dokumentationsrichtlinie (Einführung, Projektbeschreibung, Theorie mit den Fragestellungen, Arbeitsschritte, Zusammenfassung, Quellen),
* `xpath_abfragen.py`, `nbp-zu-wechselkurse.xsl`, `kursuebersicht.xsl` und `angebote_dom.py`,
* `ausgabe/wechselkurse.xml`, `ausgabe/kursuebersicht.html` und `ausgabe/vergleich.xml`.

Die vorgegebenen Dateien (`project-ek/` mit `quellen/`, `schema/`, `pruefen.py`,
`transformieren.py`, `angebote.xml` und `requirements.txt`) sowie die `.venv` werden nicht
abgegeben.

## Bewertung

Gruppengröße: 1 Person. Zeitrahmen: 4 UE à 50 Minuten einschließlich Dokumentation und Abgabe.
Die Bewertung erfolgt gemeinsam im EK-Bereich. Die beiden Stufen bauen aufeinander auf.
Vorlagen und Hilfen dürfen verwendet werden.

### Grundanforderungen **überwiegend erfüllt**

* Teil A: Die sieben XPath-Ausdrücke liefern die erwarteten Werte.
* Teil B: Das Stylesheet erzeugt ein Dokument, das die DTD aus der GK-Aufgabe besteht.
* Teil C: Das DOM-Skript berechnet die Gesamtkosten und erzeugt `vergleich.xml` mit der richtigen Empfehlung.
* Die Fragestellungen 1 bis 3 sind nachvollziehbar beantwortet.

### Grundanforderungen **zur Gänze erfüllt**

* Die HTML-Übersicht ist sortiert und zeigt alle drei Währungen mit den richtigen Werten.
* Die Ausgabe der Transformation wird mit `pruefen.py` auf Wohlgeformtheit und mit der DTD geprüft.
* Die Fragestellungen 4 bis 6 sind fachlich richtig beantwortet.
* Die Dokumentation beschreibt jeden Arbeitsschritt so, dass die Ergebnisse reproduziert werden können.

### Erweiterte Anforderungen **überwiegend erfüllt**

* Die Fehlerkette (Erweiterte Anforderung 5) ist mit einer Testdatei und der zugehörigen Prüfmeldung dokumentiert.

### Erweiterte Anforderungen **zur Gänze erfüllt**

* Der Gleichstand (Erweiterte Anforderung 6) ist mit einer eigenen Testdatei geprüft und dokumentiert.

*:robot: Diese Aufgabe wurde Mithilfe von KI erstellt.*

## Quellen

* W3C: „XML Path Language (XPath) Version 1.0“, W3C Recommendation, 16. November 1999; [online](https://www.w3.org/TR/xpath-10/); zuletzt geprüft am 01.12.2026.
* W3C: „XSL Transformations (XSLT) Version 1.0“, W3C Recommendation, 16. November 1999; [online](https://www.w3.org/TR/xslt-10/); zuletzt geprüft am 01.12.2026.
* W3C: „Document Object Model (DOM) Level 3 Core Specification“, W3C Recommendation, 7. April 2004; [online](https://www.w3.org/TR/DOM-Level-3-Core/); zuletzt geprüft am 01.12.2026.
* Python Software Foundation: „xml.dom.minidom – Minimal DOM implementation“, Python-Dokumentation; [online](https://docs.python.org/3/library/xml.dom.minidom.html); zuletzt geprüft am 01.12.2026.
* lxml: „XPath and XSLT with lxml“, lxml-Dokumentation; [online](https://lxml.de/xpathxslt.html); zuletzt geprüft am 01.12.2026.
* Narodowy Bank Polski: „NBP Web API“; [online](https://api.nbp.pl/en.html); zuletzt geprüft am 13.11.2026.
* W3C: „Extensible Markup Language (XML) 1.0, Fifth Edition“; [online](https://www.w3.org/TR/xml/); zuletzt geprüft am 13.11.2026.

Die Ausgangsdatei `project-ek/quellen/nbp-antwort.xml` ist die Kurstabelle 226/A/NBP/2026
vom 20.11.2026 aus der GK-Aufgabe und bleibt unverändert.

---

**Version** *20261201v1*
