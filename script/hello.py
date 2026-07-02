from jinja2 import Environment, FileSystemLoader
import json
import sys
from jinja2 import Template

# with open("data.json", "r") as file:
#     data = json.load(file)
#
# env = Environment(loader=FileSystemLoader('.'))
# template = env.get_template('template.j2')
#
# output = template.render(data)
# print(data)
# print(output)

imie = "Dmytro"
numer = "55644"

template = Template(
    "Hello {{ imie }} ({{ numer }}). "
    "This environment is using Python version {{ version }} "
    "at location {{ executable }}."
)

print(
    template.render(
        imie=imie,
        numer=numer,
        version= sys.version,
        executable=sys.executable,
    )
)