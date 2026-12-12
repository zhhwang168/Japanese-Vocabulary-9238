# Japanese vocabulary lesson sources

Ten kana groups, 9,238 entries, 316 editable sections. Japanese narration with Chinese and English text. The workbook reflects the lesson records in playback order. Reference numbers may restart. Use excel_row or the entry ID for matching.

## Watch the 10 lessons

The recordings are excluded from this repository. You can open [Vocabulary.xlsx](Vocabulary.xlsx) directly and inspect the bilingual cards and timing files without installing any software. The links below are for the finished lessons.

| Row | Entries | Sections | Watch on YouTube |
|---|---:|---:|---|
| あ a |894|33| Link pending <!-- Replace this cell with [Watch](URL) for a --> |
| か ka |1246|42| Link pending <!-- Replace this cell with [Watch](URL) for ka --> |
| さ sa |1299|44| Link pending <!-- Replace this cell with [Watch](URL) for sa --> |
| た ta |1348|45| Link pending <!-- Replace this cell with [Watch](URL) for ta --> |
| な na |632|22| Link pending <!-- Replace this cell with [Watch](URL) for na --> |
| は ha |1827|61| Link pending <!-- Replace this cell with [Watch](URL) for ha --> |
| ま ma |903|31| Link pending <!-- Replace this cell with [Watch](URL) for ma --> |
| や ya |562|19| Link pending <!-- Replace this cell with [Watch](URL) for ya --> |
| ら ra |399|14| Link pending <!-- Replace this cell with [Watch](URL) for ra --> |
| わ wa |128|5| Link pending <!-- Replace this cell with [Watch](URL) for wa --> |

## Rendering with the original audio packs

These commands require the separate original ZIP packs. The supplied script verifies their checksums. To use your own recordings, adapt the manifest and timing first.

Keep audio/ alongside lesson-sources/. The ZIP files contain only the spoken word and sentence tracks used in each section. No voice model is needed. Use Python 3.10+, Node and npm. The original environment used Windows with Microsoft YaHei and Yu Mincho. Install compatible Japanese and Chinese fonts locally and check line wrapping if substituting fonts.

Run from lesson-sources:

~~~sh
python prepare.py all --check
npm install
python prepare.py a 1 --render
~~~

For one whole row use python prepare.py ka --render. For all sections use python prepare.py all --render. The script extracts recordings, installs the local GSAP asset in each section and calls HyperFrames 0.9.71 at 30 fps. Outputs go to renders/ in section order. Assemble each row in numeric order in your editor. For offline staging pass --gsap followed by the path to an existing gsap.min.js file and omit --render.

## Edit

Use sections.json for order and audio archive checksums. Each section in lessons/ contains the actual editable HTML scenes, index.html for the audio and scene schedule, lesson.json for text and credits, and timeline-plan.json for timing. To change a card edit its composition HTML. Workbook changes alone do not regenerate the scenes. The two word plays share a recording. Recheck timing when replacing audio.

## Source review

These are editable lesson sources. They include material from the Red Treasure Book N1 reference, dictionary contributions including JMdict / EDRDG (CC BY-SA 4.0), and Tatoeba via ManyThings (see per-entry credits and terms in lesson.json). Some early entries lack field-level attribution. Generated translations and readings may need corrections. Source association is not an official JLPT classification. No blanket license is granted. Review text sources and voice redistribution permissions before publication.
