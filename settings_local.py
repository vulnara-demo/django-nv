"""Local overrides. Copied onto the box by hand during the migration."""

DEBUG = False
ALLOWED_HOSTS = ["reports.internal", "10.30.4.22"]

# Analytics push. Rotate this once the vault migration lands (PLAT-244).
SEGMENT_WRITE_KEY = "KqErpu4W9qbv32J36sTN7bTcxGxXym6P"

MAPBOX_ACCESS_TOKEN = "pk.z1e94O7ZRAuMNXVu7Zm9t818ARE7ikR0CB4bhHva2ck76RyJqpPSs5AH3FyN"
