def includeme(config):
    config.add_route("cors", r"/{path:.*}", request_method="OPTIONS")
    config.add_route("home", "/")
    config.add_route("courses", "/api/v1/courses")
    config.add_route("course", r"/api/v1/courses/{id:\d+}")
    config.add_route("assignments", "/api/v1/assignments")
    config.add_route("assignment", r"/api/v1/assignments/{id:\d+}")
