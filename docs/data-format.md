# Data formats

## Canonical story source

UTF-8 Markdown in any checked-out project repository, headings (#, ##), prose, local image links such as ![caption](assets/image.png), and display LaTeX $$...$$. HTTP(S) evidence links like [paper](https://example.org/paper) are retained in slide proposal. Images stay in source repository.

## Reviewable slide plan JSON v1

~~~json
{
  "format": "tool-slide-plan-v1",
  "source": {
    "path": "../research/story.md",
    "sha256": "hash-of-source-file",
    "git": {
      "repository": "https://github.com/org/project",
      "commit": "immutable-git-commit-sha",
      "permalink": "https://github.com/org/project/blob/sha/story.md"
    }
  },
  "slides": [{
    "id": "draft-01",
    "source_line": 1,
    "source_heading": "Problem statement",
    "title": "Editable slide-language title",
    "body": ["Reviewer-approved concise content"],
    "images": ["assets/evidence.png"],
    "equations": ["x + y"],
    "evidence_urls": ["https://example.org/paper"]
  }]
}
~~~

Optional source.git metadata appears only for supported GitHub remote. It describes last committed state, not uncommitted edits; source.sha256 tracks exact local bytes. Editing title/body is permitted but requires human editorial review. Runtime validation verifies image/math/evidence references exist in source section. Current renderer presents math as literal LaTeX.
