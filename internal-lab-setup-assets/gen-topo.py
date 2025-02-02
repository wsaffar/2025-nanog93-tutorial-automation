#!/usr/bin/python3
import jinja2

TEMPLATE_FILE = "workshop.clab.yml.j2"
LAB_ID_START = 1
LAB_ID_END = 18  # inclusive

templateLoader = jinja2.FileSystemLoader(searchpath="./")
templateEnv = jinja2.Environment(loader=templateLoader)
template = templateEnv.get_template(TEMPLATE_FILE)

for i in range(LAB_ID_START, LAB_ID_END + 1):
    with open(f"workshop{i}.clab.yml", "w") as f:
        outputText = template.render(id=i)
        f.write(outputText)
