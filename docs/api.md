# API

CLI: `tool-slide inspect TEMPLATE.pptx`; `tool-slide fill --docx FILE.docx --template TEMPLATE.pptx --output OUT.pptx [--allow-unused]`.

Python functions: `extract_fields(path) -> dict[str,str]`, `placeholders(deck) -> set[str]`, `fill_template(source, fields, output, strict=True) -> int`. No gRPC, protobuf or remote API in scope.
