def infer_modules(section_hierarchy):
    modules = []

    for section in section_hierarchy:
        module = {
            "module": section["title"],
            "Description": summarize(section["content"]),
            "Submodules": {}
        }

        for sub in section["subsections"]:
            module["Submodules"][sub["title"]] = summarize(sub["content"])

        modules.append(module)

    return modules


def summarize(text_blocks):
    text = " ".join(text_blocks)
    return text[:400] + "..." if len(text) > 400 else text
