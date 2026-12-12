# Japanese Vocabulary · 日语常用词汇

**9,238 entries · 10 video lessons · Japanese with Chinese and English translations**

[Download the Excel workbook](https://github.com/zhhwang168/Japanese-Vocabulary-9238/raw/refs/heads/main/Vocabulary.xlsx) · [Watch the series](https://www.youtube.com/playlist?list=PLUjASI3Eo95A) · [Browse the lesson files](lessons)

I started these lessons with an Excel workbook and a VBA button that read each word aloud. Years later, I returned to the unfinished series and completed all ten kana groups, from あ行 to わ行. You can study from the spreadsheet or follow along on YouTube. This repository contains the editable lesson materials. Audio recordings and finished videos are excluded.

**中文使用说明**　全套共 10 集，按假名读音排列，收录 9,238 个词条。点击上方链接下载 Excel 词表，或从下表选择对应的视频。每个单词朗读两遍，再读一遍日语例句，画面同时显示中文和英文翻译。第一集あ行包含 894 个词条。

## Watch the 10 lessons

[Full YouTube playlist](https://www.youtube.com/playlist?list=PLUjASI3Eo95A) · [How I made the series](https://www.youtube.com/watch?v=Mf0ktUy5mDc)

Choose a row to start studying. Each video reads the word twice and then gives a Japanese example with Chinese and English translations.

| Row | Entries | Sections | Watch on YouTube |
|---|---:|---:|---|
| あ a |894|33| [Watch lesson 1](https://www.youtube.com/watch?v=OlDWRtHfRkg) |
| か ka |1246|42| [Watch lesson 2](https://www.youtube.com/watch?v=U8wnyHw038s) |
| さ sa |1299|44| [Watch lesson 3](https://www.youtube.com/watch?v=ZxnxxaPUy9o) |
| た ta |1348|45| [Watch lesson 4](https://www.youtube.com/watch?v=wBdKoWnU9co) |
| な na |632|22| [Watch lesson 5](https://www.youtube.com/watch?v=7uA_CIBrD50) |
| は ha |1827|61| [Watch lesson 6](https://www.youtube.com/watch?v=_y-VhwGdprk) |
| ま ma |903|31| [Watch lesson 7](https://www.youtube.com/watch?v=5aqyvLow_KE) |
| や ya |562|19| [Watch lesson 8](https://www.youtube.com/watch?v=gZcYmKHY3Xo) |
| ら ra |399|14| [Watch lesson 9](https://www.youtube.com/watch?v=VJ2413TY3Dc) |
| わ wa |128|5| [Watch lesson 10](https://www.youtube.com/watch?v=AcAV0Lx-fXw) |

## Explore the lesson files

Start with [section 001 of the あ row](lessons/a/001). The five cards include 愛 and 藍. Both are read あい. Compare the examples to see which meaning fits.

| File | What to look for |
|---|---|
| [Vocabulary.xlsx](Vocabulary.xlsx) | All entries in playback order. Columns A–C give the word, reading and part of speech. D–E give Chinese and English meanings. F–H contain the example and its translations. The reference number in I can repeat. |
| [lesson.json](lessons/a/001/lesson.json) | Readings, translations, source notes and the matching Excel row. Use the entry ID or `excel_row` to report corrections. |
| [compositions](lessons/a/001/compositions) | Edit the HTML for each card here. Changing the workbook alone does not rebuild the cards. |
| [timeline-plan.json](lessons/a/001/timeline-plan.json) | When the word repeats and when the example starts. |
| [sections.json](sections.json) | Playback order and checksums for all 316 sections. |

## Rendering with the original audio packs

These commands require the separate original ZIP packs. The supplied script verifies their checksums. To use your own recordings, adapt the manifest and timing first.

Place the `audio/` directory next to the repository directory. The ZIP files contain only the spoken word and sentence tracks used in each section. No voice model is needed. Use Python 3.10+, Node and npm. The original environment used Windows with Microsoft YaHei and Yu Mincho. Install compatible Japanese and Chinese fonts locally and check line wrapping if substituting fonts.

Run these commands from the repository root.

~~~sh
python prepare.py all --check
npm install
python prepare.py a 1 --render
~~~

For one whole row use python prepare.py ka --render. For all sections use python prepare.py all --render. The script extracts recordings, installs the local GSAP asset in each section and calls HyperFrames 0.9.71 at 30 fps. Outputs go to renders/ in section order. Assemble each row in numeric order in your editor. For offline staging pass --gsap followed by the path to an existing gsap.min.js file and omit --render.

## Sources and corrections

The collection combines everyday dictionary entries with selected vocabulary from the *Red Treasure Book* (红宝书) N1 study materials. The N1 label records a reference match. It does not establish official JLPT level or frequency.

- [JMdict / EDRDG](https://www.edrdg.org/dokuwiki/doku.php?id=wiki:JMdict-EDICT_Dictionary_Project) contributed dictionary material under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
- [Tatoeba](https://tatoeba.org/) examples were obtained through [ManyThings](https://www.manythings.org/anki/). See the individual `lesson.json` records for sentence IDs, contributors and applicable terms, including [CC BY 2.0 France](https://creativecommons.org/licenses/by/2.0/fr/).
- Some translations and examples were written or revised with AI assistance. Some early records lack detailed attribution. Check the relevant terms before reusing individual materials. No single license covers this entire collection.

If you spot a mistake, [open an issue](https://github.com/zhhwang168/Japanese-Vocabulary-9238/issues/new) with the word, Excel row, suggested correction and a source or video timestamp.

如发现读音、词义或例句有误，请在 Issues 中注明单词、Excel 行号、修改建议及参考来源或视频时间点。
