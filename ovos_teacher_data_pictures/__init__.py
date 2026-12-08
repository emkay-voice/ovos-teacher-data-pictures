"""Pictures for Emkay – a picture for a word, for the teachers and the games.

Data only, no code that runs: teacher-core finds it through the
``ovos.teacher.data`` entry point (``ovos_teacher_core.data.get("pictures")``),
and any other skill can use ``DATA["path"]`` directly. The files in ``data/``
are Twemoji's pictures, licensed CC BY 4.0 (see LICENSE and CREDITS.md).
"""
from os.path import dirname, join

DATA = {"path": join(dirname(__file__), "data"),
        "license": "CC BY 4.0",
        "credit": "Pictures from Twemoji (github.com/jdecked/twemoji), "
                  "Copyright 2020 Twitter, Inc and other contributors"}
