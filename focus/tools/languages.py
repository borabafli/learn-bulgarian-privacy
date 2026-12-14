#!/usr/bin/env python3
"""Fill in the language menu and hreflang links of every Focus page, and check the pages.

English pages are at the top of focus/, every other language in focus/<code>/ with the same
file names. Each page marks the places to fill with <!-- languages --><!-- /languages --> (in the
body) and <!-- alternates --><!-- /alternates --> (in the head). Run after adding or editing a page:

    python3 focus/tools/languages.py          # rewrite the menus, then check
    python3 focus/tools/languages.py --check  # check only
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = 'https://borabafli.github.io/learn-bulgarian-privacy/focus'
PATH = '/learn-bulgarian-privacy/focus'
PAGES = ['index.html', 'privacy-policy.html', 'terms-of-service.html', 'support.html']
# (folder, hreflang / html lang, name in its own language)
LANGUAGES = [
    ('en', 'en', 'English'),
    ('tr', 'tr', 'Türkçe'),
    ('de', 'de', 'Deutsch'),
    ('fr', 'fr', 'Français'),
    ('es', 'es', 'Español'),
    ('pt', 'pt-BR', 'Português (Brasil)'),
    ('it', 'it', 'Italiano'),
    ('nl', 'nl', 'Nederlands'),
    ('pl', 'pl', 'Polski'),
    ('ja', 'ja', '日本語'),
    ('ko', 'ko', '한국어'),
]
MENU_LABEL = {
    'en': 'Language', 'tr': 'Dil', 'de': 'Sprache', 'fr': 'Langue', 'es': 'Idioma', 'pt': 'Idioma',
    'it': 'Lingua', 'nl': 'Taal', 'pl': 'Język', 'ja': '言語', 'ko': '언어',
}


def folder_path(folder: str) -> pathlib.Path:
    return ROOT if folder == 'en' else ROOT / folder


def url(folder: str, page: str, absolute: bool) -> str:
    base = SITE if absolute else PATH
    return f"{base}/{'' if folder == 'en' else folder + '/'}{page}"


def menu(current: str, page: str) -> str:
    links = []
    for folder, lang, name in LANGUAGES:
        attrs = ' class="current" aria-current="page"' if folder == current else ''
        links.append(f'<a href="{url(folder, page, False)}"{attrs} hreflang="{lang}" lang="{lang}">{name}</a>')
    return (f'<nav class="languages" aria-label="{MENU_LABEL[current]}">\n      '
            + '\n      '.join(links) + '\n    </nav>')


def alternates(page: str) -> str:
    links = [f'<link rel="alternate" hreflang="{lang}" href="{url(folder, page, True)}">' for folder, lang, _ in LANGUAGES]
    links.append(f'<link rel="alternate" hreflang="x-default" href="{url("en", page, True)}">')
    return '\n  '.join(links)


def fill(text: str, marker: str, content: str) -> str:
    pattern = re.compile(rf'<!-- {marker} -->.*?<!-- /{marker} -->', re.S)
    if not pattern.search(text):
        raise ValueError(f'marker {marker} missing')
    return pattern.sub(lambda _: f'<!-- {marker} -->\n  {content}\n  <!-- /{marker} -->' if marker == 'alternates'
                       else f'<!-- {marker} -->\n    {content}\n    <!-- /{marker} -->', text)


def main() -> int:
    check_only = '--check' in sys.argv
    problems = []
    for folder, lang, _ in LANGUAGES:
        for page in PAGES:
            file = folder_path(folder) / page
            if not file.exists():
                problems.append(f'missing {file.relative_to(ROOT)}')
                continue
            text = file.read_text(encoding='utf-8')
            try:
                new = fill(fill(text, 'alternates', alternates(page)), 'languages', menu(folder, page))
            except ValueError as e:
                problems.append(f'{file.relative_to(ROOT)}: {e}')
                continue
            new = re.sub(r'<html lang="[^"]*">', f'<html lang="{lang}">', new, count=1)
            if new != text:
                if check_only:
                    problems.append(f'{file.relative_to(ROOT)}: menu out of date')
                else:
                    file.write_text(new, encoding='utf-8')
            if 'style.css' not in new:
                problems.append(f'{file.relative_to(ROOT)}: no stylesheet')
            for href in re.findall(r'href="([^"#:]+\.html)', new):
                if not href.startswith('/') and not (file.parent / href).exists():
                    problems.append(f'{file.relative_to(ROOT)}: broken link {href}')
            if re.search(r'[\U0001F300-\U0001FAFF☀-➿]', new):
                problems.append(f'{file.relative_to(ROOT)}: emoji or pictographic symbol')
    for p in problems:
        print(p)
    print(f'{len(problems)} problem(s)' if problems else 'OK: all pages present, menus filled, links resolve')
    return 1 if problems else 0


if __name__ == '__main__':
    sys.exit(main())
