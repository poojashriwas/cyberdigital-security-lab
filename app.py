import importlib.util
import os
import sys
from pathlib import Path

from flask import Flask, render_template
from werkzeug.middleware.dispatcher import DispatcherMiddleware
from werkzeug.serving import run_simple


BASE_DIR = Path(__file__).resolve().parent


def load_project_app(module_name, project_dir):
    project_dir = Path(project_dir)
    config_module = sys.modules.pop("config", None)
    sys.path.insert(0, str(project_dir))

    try:
        spec = importlib.util.spec_from_file_location(
            module_name,
            project_dir / "app.py",
        )
        if spec is None or spec.loader is None:
            raise ImportError(f"Unable to load Flask app from {project_dir}")

        module = importlib.util.module_from_spec(spec)
        sys.modules[module_name] = module
        spec.loader.exec_module(module)
        return module.app
    finally:
        sys.path.remove(str(project_dir))
        if config_module is not None:
            sys.modules["config"] = config_module


sentinel_app = load_project_app(
    "sentinel_project_app",
    BASE_DIR / "SentinelSecurity",
)
photo_app = load_project_app(
    "photo_forensics_project_app",
    BASE_DIR / "PhotoForensics",
)

sentinel_app.config.update(
    SESSION_COOKIE_NAME="sentinel_session",
    SESSION_COOKIE_PATH="/sentinel",
)
photo_app.config.update(
    SESSION_COOKIE_NAME="photo_forensics_session",
    SESSION_COOKIE_PATH="/photo-forensics",
)

showcase_app = Flask(
    "combined_security_showcase",
    template_folder=str(BASE_DIR / "showcase_templates"),
    static_folder=None,
    root_path=str(BASE_DIR),
)


@showcase_app.route("/")
def home():
    return render_template("showcase.html")


application = DispatcherMiddleware(
    showcase_app,
    {
        "/sentinel": sentinel_app,
        "/photo-forensics": photo_app,
    },
)
app = application


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "5000"))
    run_simple("0.0.0.0", port, application, use_reloader=False)
