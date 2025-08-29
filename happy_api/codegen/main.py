from datamodel_code_generator.parser.openapi import OpenAPIParser



with open("openapi.json") as f:
    source = f.read()
    parser = OpenAPIParser(source)
    print(parser.parse())

    # o = OpenApi.model_validate_json(f.read())
    # print(o.openapi)
    # print(o.info)
    # print(o.servers)
    # pprint(o.paths["/available-commands"].get)
    # pprint(o.paths["/process"].model_extra)
