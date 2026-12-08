# Data format

DOCX Heading 1: `SLIDE: intro`; Heading 2: `FIELD: title`; plain paragraphs give value. PPTX text marker: `{{intro.title}}` must be a single formatted text run. Output is an editable, separate PPTX file. This explicit mapping prevents implicit placement guesses.
