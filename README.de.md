# AI Infrastructure Suite

<p align="center">
  <a href="README.md">English</a> ·
  <a href="README.zh-CN.md">简体中文</a> ·
  <a href="README.ja.md">日本語</a> ·
  <a href="README.ko.md">한국어</a> ·
  <a href="README.es.md">Español</a> ·
  <a href="README.pt-BR.md">Português (Brasil)</a> ·
  <a href="README.fr.md">Français</a> ·
  <strong>Deutsch</strong> ·
  <a href="README.ar.md">العربية</a>
</p>

**Der einheitliche Installer und die Kompatibilitätsschicht für portable, gesteuerte, messbare und anbieterneutrale KI-Infrastruktur.**

> Dieses Dokument ist eine übersetzte Zusammenfassung der englischen [README](README.md); maßgeblich ist die englische Fassung. Zuletzt abgeglichen: 2026-12-21. Verbesserungen von Muttersprachlern sind willkommen.

Beta · Apache-2.0 · Python 3.11 bis 3.13 · Neueste Version: [![ai-infrastructure-suite](https://img.shields.io/pypi/v/ai-infrastructure-suite.svg?label=ai-infrastructure-suite)](https://pypi.org/project/ai-infrastructure-suite/)

## Überblick

`ai-infrastructure-suite` ist ein schlankes Metapaket des Linux-of-AI-Ökosystems: Ein Befehl installiert sieben unabhängige Komponenten, und eine kleine Diagnoseschicht zeigt, was installiert ist, ob die Versionen zusammenpassen und was noch zu tun ist. Es enthält **keinerlei Geschäftslogik der sieben Projekte**: Es installiert, beschreibt und diagnostiziert sie, und jede Komponente bleibt einzeln installier- und nutzbar. Außerdem liefert es den Bericht zum Anbieterwechsel (`ai-suite exit-report`).

Dieses Projekt gehört zum Ökosystem [Linux of AI](https://github.com/sekacorn/Linux-of-Ai) und ist auch einzeln nutzbar. Linux of AI ist ein unabhängiges Projekt und steht in keiner Verbindung zur Linux Foundation; es wird von ihr weder unterstützt noch gesponsert.

## Funktionen

- Ein Installationseinstieg mit gestuften Extras (`benchmarking`, `local`, `governance`, `observability`, `full`), damit die Standardinstallation schlank bleibt
- Versionsbereiche, die an den tatsächlich veröffentlichten Versionen ausgerichtet sind
- `ai-suite doctor`: ordnet jede Komponente als `ok`, `missing`, `incompatible`, `import_error`, `optional`, `not_checked` oder `unknown` ein
- Gestufter Kompatibilitätsbericht: Installation, Importe, CLI, Offline-Verträge und Live-Laufzeit werden getrennt berichtet, nie zu einem einzigen grünen Haken zusammengefasst
- Bericht zum Anbieterwechsel: bewertet in 12 Vektoren, wie schwer der Wechsel weg von einem Anbieter wäre (0 = am portabelsten, 100 = am stärksten gebunden oder kein Nachweis); jede Zeile nennt, welche Prüfungen der Scanner selbst erneut ausgeführt hat und was nur erklärt bleibt (attested)
- Die Suite diagnostiziert nur: Sie führt nie ein Modell aus; Wiederherstellungen werden gegen deterministische Offline-Simulationsprofile geprüft, nie als echte Wiederherstellung bei einem Anbieter; die Qualität eines Neu-Embeddings wird über **Nachbarschaftsübereinstimmung** (neighborhood agreement) gemessen, nicht als Suchqualität

## Installation

```bash
pip install ai-infrastructure-suite
pip install "ai-infrastructure-suite[full]"
```

## Schnellstart

```bash
ai-suite info
ai-suite doctor
ai-suite compatibility
ai-suite exit-report MANIFEST --json
```

## Grenzen

- Die Live-Integration zwischen den sieben Komponenten wird von diesem Paket weder getestet noch behauptet (`live_runtime` ist immer `not_checked`).
- Installiert heißt nicht funktionsfähig; die CLI-Schicht liest nur Metadaten und führt nichts aus.
- Importprüfungen führen den Importcode von Drittpaketen aus; verwenden Sie `--no-imports`, wenn das nicht akzeptabel ist.
- Keine Integritätsprüfung über pip hinaus (keine Signaturen, keine Hash-Pins), und die Suite prüft nicht die Sicherheit der Komponenten.
- `ai-suite` diagnostiziert, repariert aber nicht. Der Bericht zum Anbieterwechsel ist keine Rechtsberatung.

## Sicherheit

Es wurden keine Sicherheitshinweise veröffentlicht.

Melden Sie eine Schwachstelle über **Report a vulnerability** im Security-Tab (private Schwachstellenmeldung von GitHub), nicht über ein öffentliches Issue. Siehe [SECURITY.md](SECURITY.md).

## Vollständige Dokumentation (Englisch)

Befehle, Konfiguration, API und die vollständige Liste der Grenzen stehen in der englischen [README](README.md).

## Lizenz

Veröffentlicht unter der [Apache License 2.0](LICENSE).
