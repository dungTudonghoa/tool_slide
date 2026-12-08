# Design

Preserve layout by replacing only existing complete text-run placeholders `{{slide.field}}` in text boxes and table cells. DOCX uses Heading 1 `SLIDE: id` and Heading 2 `FIELD: name`, then normal paragraphs for content. Split formatting runs and overflow require human review; never automatically reconstruct slide styling.
