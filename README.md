# <img src='https://raw.githubusercontent.com/emkay-voice/ovos-teacher-data-pictures/main/icon.png' card_color='#37474F' width='50' height='50' style='vertical-align:bottom'/> Pictures for Emkay

> **Concept** – an idea being tried out: built, but not yet used day to day.

One shared set of pictures for [Emkay](https://github.com/emkay-voice/emkay)'s
teachers and games: a dog, a red apple, a school, the number three. About
1,900 small SVG pictures, each with its name – **1 MB** in all, offline, and
sharp on any screen, as they are drawn, not photographed.

It is **data, not code**: the pictures are [Twemoji](https://github.com/jdecked/twemoji)'s
and licensed CC BY 4.0, so they live here, apart from the Apache-2.0 code
([the rule](https://github.com/emkay-voice/ovos-teacher-core/blob/main/docs/DATA.md)).
The [language teacher](https://github.com/emkay-voice/ovos-skill-language-teacher)
uses it to show a word's picture and ask what it is called.

[![Build](https://github.com/emkay-voice/ovos-teacher-data-pictures/actions/workflows/publish.yml/badge.svg)](https://github.com/emkay-voice/ovos-teacher-data-pictures/actions/workflows/publish.yml)

## Install

```
pip install ovos-teacher-data-pictures
```

Teachers find it through teacher-core: `ovos_teacher_core.data.get("pictures")`.
Any other skill can use `ovos_teacher_data_pictures.DATA["path"]`.

## What is in it

```
data/pictures.tsv.gz   name, emoji, group, SVG – one picture per line
```

The name is Unicode's, in lower case: `dog`, `red apple`, `keycap: 3`,
`flag: denmark`. Nearly every SVG has the viewBox `0 0 36 36` and no ids (three
use ids, one has another viewBox), so it can be drawn inside another picture
with a `<g transform="…">` – which is how a teacher puts it on its board. Skin
tone variants are left out.

## Building it again

```
curl -sL https://github.com/jdecked/twemoji/archive/refs/tags/v17.0.3.tar.gz | tar xz
curl -sO https://unicode.org/Public/17.0.0/emoji/emoji-test.txt
python tools/build.py twemoji-17.0.3/assets/svg emoji-test.txt ovos_teacher_data_pictures/data
```

## Questions and ideas

Ask, share an idea or show what you made in [Teachers](https://github.com/orgs/emkay-voice/discussions/categories/teachers) in Emkay's discussions – reading needs no account. Something that doesn't work goes in this repo's [issues](https://github.com/emkay-voice/ovos-teacher-data-pictures/issues).

## License

The pictures: **CC BY 4.0** – see [LICENSE](LICENSE) and [CREDITS.md](CREDITS.md).
`tools/build.py`: Apache-2.0. Made by [emkay-voice](https://github.com/emkay-voice), maintained by Andreas Lorensen.
