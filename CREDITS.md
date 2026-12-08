# Credits

The pictures in `ovos_teacher_data_pictures/data/` are
**[Twemoji](https://github.com/jdecked/twemoji)**'s emoji graphics,
Copyright 2020 Twitter, Inc and other contributors, licensed
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) (LICENSE). Twemoji
was made by Twitter and is kept up by its community at jdecked/twemoji.

The names are Unicode's (emoji-test.txt, https://unicode.org/Public/emoji/),
under the [Unicode License](https://www.unicode.org/license.txt).

## What was changed

`tools/build.py` puts them in another form:

- skin tone variants are left out – the plain picture of each is kept;
- every picture gets its Unicode name and group;
- each SVG is put on one line, in one gzipped file.

The pictures themselves are not changed. They are shared under the same
licence, CC BY 4.0.
