"""Project settings. Kedro reads the config from pipeline/conf, and only the base folder is used."""

CONF_SOURCE = "pipeline/conf"
CONFIG_LOADER_ARGS = {"base_env": "base", "default_run_env": "base"}
