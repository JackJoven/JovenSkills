"""Run a script with the pipeline's own Python environment when python3 on PATH lacks required packages.

Prefers JOVEN_EXPLAINER_PY / ~/.local/share/joven-explainer/py-env, and seamlessly falls back to
legacy RAY_EXPLAINER_PY / ~/.local/share/ray-explainer/py-env when present.
"""
import importlib.util, os, sys


def _resolve_env():
    for var in ("JOVEN_EXPLAINER_PY", "RAY_EXPLAINER_PY"):
        val = os.environ.get(var)
        if val:
            return os.path.expanduser(val)
    joven_env = os.path.expanduser("~/.local/share/joven-explainer/py-env")
    ray_env = os.path.expanduser("~/.local/share/ray-explainer/py-env")
    if os.path.exists(os.path.join(joven_env, "bin", "python")):
        return joven_env
    if os.path.exists(os.path.join(ray_env, "bin", "python")):
        return ray_env
    return joven_env


ENV = _resolve_env()


def need(*mods, optional=False):
    missing = [m for m in mods if importlib.util.find_spec(m) is None]
    if not missing:
        return
    py = os.path.join(ENV, "bin", "python")
    inside = os.path.realpath(sys.prefix) == os.path.realpath(ENV)
    if os.path.exists(py) and not inside:
        flags = ["-I"] if sys.flags.isolated else []
        os.execv(py, [py, *flags, os.path.abspath(sys.argv[0]), *sys.argv[1:]])
    if optional:
        return
    sys.exit(
        f"missing Python package(s): {', '.join(missing)} — run joven-explainer/scripts/check_setup.sh "
        f"(it builds {ENV}), or pip install them"
    )
